// Add a panel on a free edge. Never remove another screen's panel.
var fern = new Panel
if (!panels().some(function (p) {
    return p.id !== fern.id && p.screen === fern.screen && p.location === "bottom"
})) fern.location = "bottom"
fern.height = 48
fern.floating = true
fern.opacity = "translucent"
var launcher = fern.addWidget("org.kde.plasma.kickoff")
launcher.currentConfigGroup = ["General"]
launcher.writeConfig("icon", userDataPath("data") + "/fern/pewter.png")
if (knownWidgetTypes.indexOf("com.n3thshan.nokara") >= 0 ||
    fileExists(userDataPath("data") + "/plasma/plasmoids/com.n3thshan.nokara/metadata.json"))
    fern.addWidget("com.n3thshan.nokara")
var tasks = fern.addWidget("org.kde.plasma.icontasks")
var pins = ["org.kde.dolphin", "helium", "com.discord.libdiscord", "org.kde.konsole"]
    .filter(function (app) { return applicationExists(app + ".desktop") })
    .map(function (app) { return "applications:" + app + ".desktop" })
tasks.currentConfigGroup = ["General"]
if (pins.length) tasks.writeConfig("launchers", pins.join(","))
fern.addWidget("org.kde.plasma.marginsseparator")
fern.addWidget("org.kde.plasma.systemtray")
fern.addWidget("org.kde.plasma.digitalclock")
var peek = fern.addWidget("org.kde.plasma.showdesktop")
peek.currentConfigGroup = ["General"]
peek.writeConfig("icon", "fern-peek")
