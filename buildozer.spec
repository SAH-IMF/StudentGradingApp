
[app]

title = Student Grading App
package.name = studentgradingapp
package.domain = org.studentgrading

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git,__pycache__,backup,.kivy
source.exclude_patterns = *.db,*.sqlite,*.sqlite3

version = 1.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1

[app:android]

android.api = 35
android.minapi = 23
android.ndk = 28c
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = master

