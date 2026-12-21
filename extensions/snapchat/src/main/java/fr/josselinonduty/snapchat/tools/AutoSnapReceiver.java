package fr.josselinonduty.snapchat.tools;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.PowerManager;

import fr.josselinonduty.snapchat.Prefs;

/** Alarm receiver for the background auto-send / streak / Snapscore run. Runs in Snapchat's process. */
public final class AutoSnapReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent == null ? null : intent.getAction();
        final Context app = context.getApplicationContext();
        if (AutoSnapScheduler.ACTION_RUN.equals(action)) {
            final PendingResult pending = goAsync();
            try {
                Prefs.init(app);
                if (AutoStreak.isEnabled()) {
                    if (!NativeSender.isReady()) {
                        int retries = Prefs.getInt(Prefs.AUTO_COLD_RETRIES, 0);
                        if (retries < 8) {
                            Prefs.setInt(Prefs.AUTO_COLD_RETRIES, retries + 1);
                            AutoSnapScheduler.scheduleRetryIn(app, 12000L);
                            android.util.Log.i("SnapTweaksAutoStreak", "cold start: manager not ready, retry "
                                    + (retries + 1) + "/8 in 12s");
                        } else {
                            Prefs.setInt(Prefs.AUTO_COLD_RETRIES, 0);
                            AutoStreakRunner.run(app, false, (success, status) -> AutoSnapScheduler.scheduleAfterRun(app));
                        }
                        pending.finish();
                        return;
                    }
                    Prefs.setInt(Prefs.AUTO_COLD_RETRIES, 0);
                    final PowerManager.WakeLock[] lock = new PowerManager.WakeLock[1];
                    try {
                        PowerManager pm = (PowerManager) app.getSystemService(Context.POWER_SERVICE);
                        if (pm != null) {
                            lock[0] = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "SnapTweaks:AutoStreak");
                            lock[0].setReferenceCounted(false);
                            lock[0].acquire(21L * 60L * 1000L);
                        }
                    } catch (Throwable ignored) {
                    }
                    try {
                        AutoStreakRunner.run(app, false, (success, status) -> {
                            try { AutoSnapScheduler.scheduleAfterRun(app); } catch (Throwable ignored) {}
                            try { if (lock[0] != null && lock[0].isHeld()) lock[0].release(); } catch (Throwable ignored) {}
                            try { pending.finish(); } catch (Throwable ignored) {}
                        });
                    } catch (Throwable t) {
                        try { AutoSnapScheduler.scheduleAfterRun(app); } catch (Throwable ignored) {}
                        try { if (lock[0] != null && lock[0].isHeld()) lock[0].release(); } catch (Throwable ignored) {}
                        try { pending.finish(); } catch (Throwable ignored) {}
                    }
                    return;
                }
                if (PhotoSnapRunner.isPhotoMode()) {
                    runPhotoMode(app, pending);
                    return;
                }
                if (!NativeSender.isReady()) {
                    // Cold process started by the alarm: Snapchat initializes its native
                    // ConversationManager asynchronously (observed ~50 s after process start on
                    // this device). Re-arm the same broadcast alarm every 12 s (max 8 retries,
                    // ~96 s) instead of trying to start an Activity, which Android 15+ BAL blocks.
                    int retries = Prefs.getInt(Prefs.AUTO_COLD_RETRIES, 0);
                    if (retries < 8) {
                        Prefs.setInt(Prefs.AUTO_COLD_RETRIES, retries + 1);
                        AutoSnapScheduler.scheduleRetryIn(app, 12000L);
                        android.util.Log.i("SnapTweaksAutoSnap", "cold start: manager not ready, retry "
                                + (retries + 1) + "/8 in 12s");
                    } else {
                        Prefs.setInt(Prefs.AUTO_COLD_RETRIES, 0);
                        android.util.Log.w("SnapTweaksAutoSnap", "cold start: manager still not ready after 8 retries");
                        try {
                            AutoSnapRunner.run(app, (success, status) -> AutoSnapScheduler.scheduleAfterRun(app));
                        } catch (Throwable ignored) {
                        }
                    }
                    pending.finish();
                    return;
                }
                Prefs.setInt(Prefs.AUTO_COLD_RETRIES, 0);
            } catch (Throwable t) {
                android.util.Log.w("SnapTweaksAutoSnap", "cold init retry failed: " + t);
            }
            final PowerManager.WakeLock[] lock = new PowerManager.WakeLock[1];
            try {
                long budget = Math.min(AutoSnapRunner.expectedRuntimeMs() + 15000L, 21L * 60L * 1000L);
                PowerManager pm = (PowerManager) app.getSystemService(Context.POWER_SERVICE);
                if (pm != null) {
                    lock[0] = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "SnapTweaks:AutoSnap");
                    lock[0].setReferenceCounted(false);
                    lock[0].acquire(budget);
                }
            } catch (Throwable ignored) {
            }
            try {
                AutoSnapRunner.run(app, (success, status) -> {
                    try {
                        AutoSnapScheduler.scheduleAfterRun(app);
                    } catch (Throwable ignored) {
                    }
                    try {
                        if (lock[0] != null && lock[0].isHeld()) lock[0].release();
                    } catch (Throwable ignored) {
                    }
                    try {
                        pending.finish();
                    } catch (Throwable ignored) {
                    }
                });
            } catch (Throwable t) {
                try {
                    AutoSnapScheduler.scheduleAfterRun(app);
                } catch (Throwable ignored) {
                }
                try {
                    if (lock[0] != null && lock[0].isHeld()) lock[0].release();
                } catch (Throwable ignored) {
                }
                try {
                    pending.finish();
                } catch (Throwable ignored) {
                }
            }
        }
    }

    /**
     * Photo-Snap mode: drives Snapchat's own camera UI (chat list -> recipient reply camera ->
     * STREAK lens -> capture -> send). Needs SYSTEM_ALERT_WINDOW ("Display over other apps") so
     * Android 15+ accepts the activity start from this background receiver; if missing, the run
     * fails fast with a clear status instead of retrying the manager capture loop.
     */
    private static void runPhotoMode(final Context app, final android.content.BroadcastReceiver.PendingResult pending) {
        final PowerManager.WakeLock[] lock = new PowerManager.WakeLock[1];
        try {
            long budget = Math.min(PhotoSnapRunner.expectedRuntimeMs() + 20000L, 21L * 60L * 1000L);
            PowerManager pm = (PowerManager) app.getSystemService(Context.POWER_SERVICE);
            if (pm != null) {
                lock[0] = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "SnapTweaks:PhotoSnapAlarm");
                lock[0].setReferenceCounted(false);
                lock[0].acquire(budget);
            }
        } catch (Throwable ignored) {
        }
        try {
            PhotoSnapRunner.run(app, (success, status) -> {
                try {
                    AutoSnapScheduler.scheduleAfterRun(app);
                } catch (Throwable ignored) {
                }
                try {
                    if (lock[0] != null && lock[0].isHeld()) lock[0].release();
                } catch (Throwable ignored) {
                }
                try {
                    pending.finish();
                } catch (Throwable ignored) {
                }
            });
        } catch (Throwable t) {
            try {
                AutoSnapScheduler.scheduleAfterRun(app);
            } catch (Throwable ignored) {
            }
            try {
                if (lock[0] != null && lock[0].isHeld()) lock[0].release();
            } catch (Throwable ignored) {
            }
            try {
                pending.finish();
            } catch (Throwable ignored) {
            }
        }
    }
}
