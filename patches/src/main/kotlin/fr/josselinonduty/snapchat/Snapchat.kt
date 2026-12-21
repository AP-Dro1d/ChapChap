package fr.josselinonduty.snapchat

import app.morphe.patcher.patch.ApkFileType
import app.morphe.patcher.patch.AppTarget
import app.morphe.patcher.patch.BytecodePatchBuilder
import app.morphe.patcher.patch.Compatibility
import app.morphe.patcher.patch.ResourcePatchBuilder
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.patch.resourceXml
import fr.josselinonduty.snapchat.core.spoofSignaturePatch

const val META_PREFIX = "fr.josselinonduty.snapchat."
const val AUTO_SNAP_ACTION = "fr.josselinonduty.snapchat.action.AUTO_SNAP_RUN"
const val AUTO_SNAP_RECEIVER = "fr.josselinonduty.snapchat.tools.AutoSnapReceiver"
const val AUTO_SNAP_BOOT_RECEIVER = "fr.josselinonduty.snapchat.tools.AutoSnapBootReceiver"

val SNAPCHAT = Compatibility(
    name = "Snapchat",
    packageName = "com.snapchat.android",
    apkFileType = ApkFileType.APKM_REQUIRED,
    appIconColor = 0xFFFC00,
    targets = listOf(
        AppTarget(version = "14.37.0.56"),
        AppTarget(version = "14.33.1.0"),
    ),
)

// Every patch depends on the signature spoof: without it a re-signed app cannot log in.
fun snapBytecodePatch(
    name: String,
    description: String,
    default: Boolean = true,
    block: BytecodePatchBuilder.() -> Unit,
) = bytecodePatch(name, description, default) {
    compatibleWith(SNAPCHAT)
    dependsOn(spoofSignaturePatch)
    block()
}

fun snapResourcePatch(
    name: String,
    description: String,
    default: Boolean = true,
    block: ResourcePatchBuilder.() -> Unit,
) = resourcePatch(name, description, default) {
    compatibleWith(SNAPCHAT)
    dependsOn(spoofSignaturePatch)
    block()
}

/** Adds a boolean meta-data flag under <application>, read by the SnapTweaks extension. */
fun addManifestMeta(flag: String) {
    resourceXml("AndroidManifest.xml").use { manifest ->
        val app = manifest.elements("application").first()
        if (app.children("meta-data").none { it.attribute("android:name") == flag }) {
            app.appendChild("meta-data") {
                setAttribute("android:name", flag)
                setAttribute("android:value", "true")
            }
        }
    }
}
