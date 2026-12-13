# Aeryn Fern — interactive Konsole only, once per terminal.
if [[ $- == *i* && -n ${KONSOLE_VERSION:-} && -t 1 ]]; then
    PS1='\[\e[38;2;159;181;143m\]  \u\[\e[38;2;168;156;137m\]  /  \[\e[38;2;222;219;213m\]\w\n\[\e[38;2;228;200;153m\]  ❯ \[\e[0m\]'
    if [[ ${FERN_SESSION:-} != "${KONSOLE_DBUS_SERVICE:-}:${KONSOLE_DBUS_SESSION:-}" && ${COLUMNS:-80} -ge 72 ]]; then
        export FERN_SESSION="${KONSOLE_DBUS_SERVICE:-}:${KONSOLE_DBUS_SESSION:-}"
        command -v fastfetch >/dev/null && fastfetch
    fi
fi
