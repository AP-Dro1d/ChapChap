package fr.josselinonduty.snapchat.tools;

import android.content.Context;
import android.util.Log;

import java.io.BufferedWriter;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStreamWriter;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.Locale;

/** Bettercord-inspired offline chat transcript exporter backed by the local MessageVault. */
public final class ChatExporter {
    private static final String TAG = "ChapChapExporter";

    private ChatExporter() {}

    public static File export(Context context) throws Exception {
        ArrayList<MessageVault.Row> rows = MessageVault.list(false, 5000);
        File base = context.getExternalFilesDir(null);
        if (base == null) base = context.getFilesDir();
        File dir = new File(base, "ChatExports");
        if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("Could not create ChatExports folder");
        String stamp = new SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(new Date());
        File out = new File(dir, "chapchap-transcript-" + stamp + ".txt");
        SimpleDateFormat fmt = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US);
        try (BufferedWriter w = new BufferedWriter(new OutputStreamWriter(new FileOutputStream(out), StandardCharsets.UTF_8))) {
            w.write("ChapChap local chat transcript export\n");
            w.write("Generated: " + fmt.format(new Date()) + " \u00b7 rows: " + rows.size() + "\n");
            w.write("Stored locally from MessageVault; no network request was made.\n\n");
            String current = null;
            for (MessageVault.Row r : rows) {
                String conv = r.convTitle == null || r.convTitle.isEmpty() ? r.conv : r.convTitle;
                if (conv == null) conv = "unknown";
                if (!conv.equals(current)) {
                    current = conv;
                    w.write("\n=== " + conv + " ===\n");
                }
                String time = r.createdAt > 0 ? fmt.format(new Date(r.createdAt)) : "unknown time";
                String sender = r.sender == null || r.sender.isEmpty() ? "unknown" : r.sender;
                String text = r.text == null ? "" : r.text.replace("\r", "").replace("\n", " \\n ");
                w.write("[" + time + "] " + sender + (r.deleted ? " [deleted]" : "") + ": " + text + "\n");
            }
        }
        Log.i(TAG, "Exported " + rows.size() + " rows -> " + out.getAbsolutePath());
        return out;
    }
}
