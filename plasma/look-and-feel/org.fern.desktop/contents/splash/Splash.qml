import QtQuick

Rectangle {
    id: root
    property int stage: 0
    color: "#181716"
    Column {
        anchors.centerIn: parent
        spacing: 30
        Image {
            source: "pewter.png"
            width: 84
            height: width
            smooth: true
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Rectangle {
            width: 124
            height: 2
            color: "#413c36"
            Rectangle {
                height: parent.height
                width: parent.width * Math.min(1, Math.max(1, root.stage) / 6)
                color: "#c5bfb5"
                Behavior on width { NumberAnimation { duration: 180 } }
            }
        }
    }
}
