import javax.inject.Inject

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// The web app in papayes/ is the single source: it is copied into the APK's assets at build time.
abstract class CopyWebApp : DefaultTask() {
    @get:InputFile abstract val indexHtml: RegularFileProperty
    @get:InputFile abstract val manifest: RegularFileProperty
    @get:InputDirectory abstract val icons: DirectoryProperty
    @get:OutputDirectory abstract val outputDir: DirectoryProperty
    @get:Inject abstract val fs: FileSystemOperations

    @TaskAction
    fun run() {
        fs.sync {
            into(outputDir.get().dir("web"))
            from(indexHtml)
            from(manifest)
            from(icons) { into("icons") }
        }
    }
}

val copyWebApp = tasks.register<CopyWebApp>("copyWebApp") {
    indexHtml.set(file("../../index.html"))
    manifest.set(file("../../manifest.webmanifest"))
    icons.set(file("../../icons"))
}

android {
    namespace = "com.betterdigs.papayes"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.betterdigs.papayes"
        minSdk = 24
        targetSdk = 34
        // CI passes the run number so each new APK installs over the previous one (sales are kept).
        versionCode = (System.getenv("VERSION_CODE") ?: "1").toInt()
        versionName = "1.0." + (System.getenv("VERSION_CODE") ?: "0")
    }

    signingConfigs {
        // Fixed key committed in the repo: every build has the same signature, so updates
        // install without uninstalling (uninstalling would erase the sales on the phone).
        create("papayes") {
            storeFile = file("../keystore/papayes.jks")
            storePassword = "papayes2026"
            keyAlias = "papayes"
            keyPassword = "papayes2026"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("papayes")
        }
        debug {
            signingConfig = signingConfigs.getByName("papayes")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

androidComponents {
    onVariants { variant ->
        variant.sources.assets?.addGeneratedSourceDirectory(copyWebApp, CopyWebApp::outputDir)
    }
}

dependencies {
    implementation("androidx.webkit:webkit:1.12.1")
}
