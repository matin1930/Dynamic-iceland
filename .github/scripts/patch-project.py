from pathlib import Path
import sys

project = Path(sys.argv[1])
controller = project / "app/src/main/java/com/ariomatan/dynamiciceland/overlay/IslandOverlayController.kt"
gradle = project / "app/build.gradle.kts"

source = controller.read_text(encoding="utf-8")
replacements = {
    "import androidx.lifecycle.ViewTreeLifecycleOwner\n": "import androidx.lifecycle.setViewTreeLifecycleOwner\n",
    "import androidx.lifecycle.ViewTreeViewModelStoreOwner\n": "import androidx.lifecycle.setViewTreeViewModelStoreOwner\n",
    "import androidx.savedstate.ViewTreeSavedStateRegistryOwner\n": "import androidx.savedstate.setViewTreeSavedStateRegistryOwner\n",
    "ViewTreeLifecycleOwner.set(this, owner)": "setViewTreeLifecycleOwner(owner)",
    "ViewTreeSavedStateRegistryOwner.set(this, owner)": "setViewTreeSavedStateRegistryOwner(owner)",
    "ViewTreeViewModelStoreOwner.set(this, owner)": "setViewTreeViewModelStoreOwner(owner)",
}
for old, new in replacements.items():
    if old not in source:
        raise SystemExit(f"Expected source text not found: {old.strip()}")
    source = source.replace(old, new)
controller.write_text(source, encoding="utf-8")

build = gradle.read_text(encoding="utf-8")
anchor = '    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.7.0")'
addition = anchor + '\n    implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.7.0")'
if "lifecycle-viewmodel-ktx:2.7.0" not in build:
    if anchor not in build:
        raise SystemExit("Gradle dependency insertion point not found")
    build = build.replace(anchor, addition)
    gradle.write_text(build, encoding="utf-8")

print("Patched ComposeView tree-owner APIs and added lifecycle-viewmodel-ktx.")

# Build workflow trigger for Dynamic Iceland v1.4.0.
