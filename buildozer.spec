
[app]

title = J.A.R.V.I.S.

package.name = jarvis
package.domain = org.starkindustries

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 1.0

requirements = python3,kivy,requests,plyer

orientation = portrait

fullscreen = 0

android.permissions = INTERNET

android.api = 33
android.minapi = 23

android.archs = arm64-v8a

android.skip_update = True

[buildozer]

log_level = 2

warn_on_root = 1
