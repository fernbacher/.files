"""Build Fern SVG icons into a new directory. Python 3, no dependencies."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
root.mkdir()
contexts = {}
ink, silver = '#292422', '#d2cbc0'
gold, sage, blue, mauve, clay, teal = '#deb379','#a5b993','#8faac3','#aaa1ca','#ce927e','#88b7ae'

def emit(group, names, art, size=24):
    contexts[group] = True
    directory = root / group
    directory.mkdir(exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
           f'viewBox="0 0 {size} {size}" stroke-linejoin="round" stroke-linecap="round">'
           f'{art}</svg>\n')
    for name in names.split():
        with (directory / (name+'.svg')).open('x') as out:
            out.write(svg)

def line(d, c=silver, w=1.7):
    return f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>'

def fill(d,c):
    return f'<path fill="{c}" d="{d}"/>'

def dot(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

def ring(x,y,r,c=ink,w=1.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'

home='M4 11L12 4 20 11V20H15V14H9V20H4Z'
down='M12 3V16M6 10L12 16 18 10M4 21H20'
photo='M3 18L9 11 13 15 17 9 22 17M7 6H8'
music='M10 17V6L20 3V15M10 17a3.5 2.5 0 1 1-7 0a3.5 2.5 0 1 1 7 0M20 15a3 2.5 0 1 1-6 0a3 2.5 0 1 1 6 0'
doc='M5 3H15L19 7V21H5ZM9 11H15M9 15H14'
code='M7 6L2 12 7 18M17 6L22 12 17 18M14 4L10 20'
play='M6 4L20 12 6 20Z'
screen='M2 4H22V17H2ZM12 17V21M7 21H17'
lock='M5 10H19V21H5ZM8 10V7a4 4 0 0 1 8 0V10M12 14V17'
heart='M12 20L4 12C-2 5 7 1 12 7C17 1 26 5 20 12Z'
pad='M3 9Q4 5 7 6H17Q20 5 21 9L23 18Q22 21 17 16H7Q2 21 1 18ZM6 11H10M8 9V13M16 12h.2M18 10h.2'
mail='M2 5H22V19H2ZM2 6L12 13 22 6'
cloud='M6 18a5 5 0 0 1 0-10a6 6 0 0 1 12 2a4 4 0 0 1 0 8Z'
trash='M4 6H20M9 3H15M6 6L7 21H17L18 6M10 10V17M14 10V17'
drive='M2 14L5 5H19L22 14V19H2ZM2 14H22M17 16.5h1'
term='M5 6L12 12 5 18M13 18H20'
sliders='M2 5H22M2 12H22M2 19H22'
chart='M1 13H6L10 4 14 20 18 11H23'
star='M12 2L15 9 22 10 17 15 18 22 12 18 6 22 7 15 2 10 9 9Z'
def folder(mark='',face='#58514a'):
    art=fill('M5 49V16Q5 10 11 10H24L31 16H53Q59 16 59 22V49Q59 54 54 54H10Q5 54 5 49Z','#8e806f')
    art+=line('M13 19H51','#dfd8ca',3)
    art+=fill('M4 26Q4 21 9 21H55Q60 21 60 26L58 49Q58 54 53 54H11Q6 54 6 49Z',face)
    art+=line('M8 22H56','#b4a896',1.8)
    if mark:
        art+=f'<g transform="translate(17 22.5) scale(1.25)">{line(mark,"#e1d9cb",2.1)}</g>'
    return art

for names,mark in [
 ('folder inode-directory folder-open folder-visiting folder-normal',''),
 ('user-home folder-home',home),('folder-download folder-downloads',down),
 ('folder-pictures folder-images folder-image folder-photos',photo),
 ('folder-music folder-sound',music),('folder-documents folder-text folder-templates',doc),
 ('folder-videos folder-video folder-movies',play),('folder-desktop user-desktop desktop',screen),
 ('folder-development folder-code folder-projects',code),('folder-favorites folder-favorite',heart),
 ('folder-encrypted folder-locked folder-private',lock),('folder-games folder-steam',pad),
 ('folder-mail',mail),('folder-cloud folder-nextcloud folder-gdrive folder-remote',cloud),
 ('folder-publicshare folder-public folder-shared folder-network','M3 11H16L11 6M16 11L11 16M5 15V20H21V5'),
 ('folder-important','M12 4V14M12 19v.2'),('folder-bookmark','M6 3H18V21L12 17 6 21Z')]:
    emit('Places',names,folder(mark),64)
for col,c in zip('blue red green yellow orange violet cyan pink grey black brown magenta'.split(),
                 ['#546779','#84574e','#586c52','#8a764a','#946445','#705d80','#466e70','#895f70','#62605d','#393635','#705844','#78506d']):
    emit('Places','folder-'+col,folder('',c),64)

def tile(c,mark,round_=False):
    bg=dot(12,12,10,c) if round_ else f'<rect x="2" y="2" width="20" height="20" rx="5.6" fill="{c}"/>'
    return bg+f'<g transform="translate(4 4) scale(.66667)">{line(mark,ink,2.4)}</g>'

emit('Applications','org.kde.dolphin dolphin system-file-manager file-manager',folder('M3 9H8M12 9H21M3 15H8M12 15H18'),64)
emit('Applications','utilities-terminal konsole org.kde.konsole terminal',tile(sage,term))
emit('Applications','systemsettings systemsettings5 preferences-system org.kde.systemsettings preferences-desktop',
     tile(gold,sliders)+dot(9,7.3,1.7,ink)+dot(15,12,1.7,ink)+dot(10,16.7,1.7,ink))
emit('Applications','discord com.discord.libdiscord com.discordapp.Discord discord-canary vesktop dev.vencord.Vesktop',
     tile(mauve,'M12 12h0')+fill('M7 8L10 7 10.5 8H13.5L14 7 17 8Q19 11 19 15L16 17 15 15.5 16 14Q12 16 8 14L9 15.5 8 17 5 15Q5 11 7 8',ink)+dot(9.6,12,1.1,mauve)+dot(14.4,12,1.1,mauve))
emit('Applications','steam Steam com.valvesoftware.Steam',dot(12,12,10,blue)+ring(15.5,8.5,3.5)+dot(15.5,8.5,1.65,ink)+ring(8.5,15.5,2.4)+line('M2.6 12.8L8.5 15.5M8.5 13L12 8M11 16L16 12',ink,1.65))
emit('Applications','helium net.imput.helium',dot(12,12,10,'#9bacca')+''.join(f'<ellipse cx="12" cy="12" rx="7" ry="2.6" transform="rotate({a} 12 12)" stroke="{ink}" stroke-width="1.25" fill="none"/>' for a in (0,60,120)))
emit('Applications','firefox org.mozilla.firefox firefox-esr',
     dot(12,12,10,'#dc9c6e')+
     fill('M5 6L9 8Q11 7 14 8L12 10L14 11L11 12Q8 15 13 16Q19 15 16 10L15 6Q21 10 19 15C16 22 5 20 5 13L6 10Z',ink)+
     dot(9,10,.75,gold))
for names,c,d in [
 ('mpv io.mpv.Mpv dragon',mauve,play),('org.kde.gwenview gwenview',teal,photo),
 ('org.kde.kate kate kwrite org.kde.kwrite accessories-text-editor',blue,doc),
 ('org.kde.ark ark utilities-archiver',gold,'M3 4H21V9H3ZM5 9V20H19V9M10 13H14'),
 ('org.kde.plasma-systemmonitor plasma-systemmonitor utilities-system-monitor',sage,chart),
 ('io.github.Faugus.faugus-launcher applications-games',clay,pad),
 ('org.kde.elisa elisa multimedia-player',clay,music),
 ('org.kde.kalk accessories-calculator kcalc',teal,'M4 7H12M8 3V11M15 7H21M5 15L11 21M11 15L5 21M15 16H21M15 20H21'),
 ('qbittorrent org.qbittorrent.qBittorrent',blue,down),
 ('org.kde.spectacle spectacle camera-photo',clay,'M3 8V3H8M16 3H21V8M3 16V21H8M16 21H21V16M16 12a4 4 0 1 1-8 0a4 4 0 1 1 8 0'),
 ('plasmadiscover org.kde.discover',teal,'M4 8H20L21 21H3ZM8 10V7a4 4 0 0 1 8 0V10'),
 ('org.kde.kclock preferences-system-time',gold,'M21 12a9 9 0 1 1-18 0a9 9 0 1 1 18 0M12 6V12L16 15'),
 ('kwalletmanager kwalletmanager5',sage,lock)]:
    emit('Applications',names,tile(c,d))

for names,c,d in [
 ('text-plain text-x-generic text-markdown application-rtf text-x-log text-x-readme text-x-markdown application-msword application-vnd.oasis.opendocument.text application-vnd.openxmlformats-officedocument.wordprocessingml.document',silver,'M3 6H21M3 12H21M3 18H14'),
 ('text-csv application-vnd.ms-excel application-vnd.oasis.opendocument.spreadsheet application-vnd.openxmlformats-officedocument.spreadsheetml.sheet',sage,'M3 4H21V20H3ZM3 10H21M3 15H21M10 4V20'),
 ('application-vnd.ms-powerpoint application-vnd.oasis.opendocument.presentation application-vnd.openxmlformats-officedocument.presentationml.presentation',clay,screen),
 ('text-css text-x-csrc text-x-c++src text-x-rust text-x-java application-xml text-xml application-toml application-yaml text-x-sass text-javascript application-x-desktop application-x-php text-x-cmake text-x-kotlin',teal,code),
 ('application-x-xz application-zstd application-x-zstd-compressed-tar application-x-xz-compressed-tar application-x-bzip-compressed-tar application-x-bzip application-vnd.rar application-x-rpm application-vnd.debian.binary-package',gold,'M3 7L12 2 21 7V17L12 22 3 17ZM3 7L12 12 21 7M12 12V22'),
 ('image-avif image-heif image-heic image-bmp image-tiff image-x-icon image-x-xcf image-jxl image-vnd.microsoft.icon',sage,photo),
 ('audio-wav audio-x-wav audio-x-flac audio-x-vorbis+ogg audio-x-opus+ogg audio-aac audio-mp4',mauve,music),
 ('video-webm video-mpeg video-quicktime video-x-msvideo video-x-flv video-ogg',blue,play),
 ('application-x-cd-image application-x-iso9660-image application-x-raw-disk-image',silver,drive),
 ('application-x-appimage application-vnd.appimage application-x-sharedlib application-x-msdownload',sage,term),
 ('application-pdf',clay,'M2 18L12 3 21 18 4 14'),
 ('image-x-generic image-png image-jpeg image-webp image-svg+xml image-gif',sage,photo),
 ('audio-x-generic audio-mpeg audio-flac audio-ogg',mauve,music),
 ('video-x-generic video-mp4 video-x-matroska',blue,play),
 ('text-x-script text-x-python text-html application-json application-javascript application-x-shellscript',teal,code),
 ('application-zip application-x-tar application-x-compressed-tar application-x-7z-compressed application-x-rar application-gzip',gold,'M9 1H14M10 6H15M9 11H14M9 16H15V21H9Z'),
 ('application-x-executable application-x-ms-dos-executable',sage,term),
 ('application-octet-stream unknown',silver,'M6 7Q6 3 12 3T18 8Q18 12 12 13V15M12 20v.2')]:
    emit('MimeTypes',names,fill('M4 2Q4 1 6 1H14L21 8V21Q21 23 19 23H6Q4 23 4 21Z','#56504a')+fill('M14 1V8H21Z',c)+f'<g transform="translate(6.5 9) scale(.5)">{line(d,c,2.7)}</g>')

for group,items in {
 'Places':[('user-trash user-trash-full trash',trash),('favorites bookmarks',star),('network-workgroup network-server',cloud)],
 'Devices':[('drive-harddisk drive-harddisk-root drive-harddisk-solidstate drive-removable-media media-removable',drive),('video-display computer',screen),('phone smartphone','M6 2H18V22H6ZM11 19H13')],
 'Actions':[('go-previous go-previous-view arrow-left','M20 12H4M12 4L4 12 12 20'),
 ('go-next go-next-view arrow-right','M4 12H20M12 4L20 12 12 20'),
 ('go-up','M12 21V3M4 11L12 3 20 11'),('go-down','M12 3V21M4 13L12 21 20 13'),
 ('go-home',home),('view-refresh reload','M20 9A8 8 0 1 0 19 16M20 3V9H14'),
 ('edit-find system-search search','M17 10a7 7 0 1 1-14 0a7 7 0 1 1 14 0M15 15L21 21'),
 ('application-menu open-menu hamburger-menu','M3 5H21M3 12H21M3 19H21'),
 ('window-close dialog-close tab-close edit-clear','M5 5L19 19M19 5L5 19'),
 ('list-add add','M4 12H20M12 4V20'),('list-remove remove','M4 12H20'),
 ('edit-delete edit-trash',trash),('document-new',doc),('media-playback-start',play),
 ('media-playback-pause','M8 5V19M16 5V19'),('view-list-icons view-grid','M3 3H10V10H3ZM14 3H21V10H14ZM3 14H10V21H3ZM14 14H21V21H14Z'),
 ('view-list-details view-list','M3 5H4M3 12H4M3 19H4M9 5H21M9 12H21M9 19H21'),
 ('edit-copy','M8 8H21V21H8ZM4 16H3V3H16V4'),('edit-cut','M5 3L19 17M19 3L5 17M8 18a3 3 0 1 1-6 0a3 3 0 1 1 6 0M22 18a3 3 0 1 1-6 0a3 3 0 1 1 6 0'),
 ('edit-paste','M8 5H4V22H20V5H16M8 2H16V7H8ZM8 12H16M8 16H14')],
 'Status':[('network-wireless-signal-excellent','M2 8Q12 0 22 8M5 12Q12 6 19 12M8 16Q12 12 16 16M12 20v.1'),
 ('notifications','M4 17H20L18 13V9a6 6 0 0 0-12 0V13ZM10 21H14') ]}.items():
    for names,d in items:
        emit(group,names+' '+' '.join(n+'-symbolic' for n in names.split()),line(d))

for level,waves in [('high','M14 9.5a3.6 3.6 0 0 1 0 5M16.4 7.3a6.7 6.7 0 0 1 0 9.4'),
                    ('medium','M14 8.5a5 5 0 0 1 0 7'),
                    ('low','M14 10a3 3 0 0 1 0 4'),
                    ('muted','M14 10l4 4m0-4-4 4')]:
    name='audio-volume-'+level
    emit('Status',name+' '+name+'-symbolic',line('M5 9.5H7.5L11 6.5V17.5L7.5 14.5H5Z'+waves,'#dedbd5',1.05))

def badge(c,art):
    return f'<rect x="2" y="2" width="20" height="20" rx="5.6" fill="{c}"/>'+art

for names,c,d in [
 ('cups printer',silver,'M6 9V3H18V9M6 17H2V9H22V17H18M6 14H18V21H6ZM17 11.5H18'),
 ('io.github.ilya_zlobintsev.LACT',teal,'M4 4H20V20H4ZM9 9H15V15H9ZM9 1V4M15 1V4M9 20V23M15 20V23M1 9H4M1 15H4M20 9H23M20 15H23'),
 ('klassy-settings',mauve,'M5 3V21M19 3L6 13M11 10L20 21'),
 ('tools-report-bug',clay,'M7 8H17V16a5 5 0 0 1-10 0ZM9 8V5H15V8M5 3L9 6M19 3L15 6M3 11H7M3 16H7M17 11H21M17 16H21M12 12V20'),
 ('kmenuedit',gold,'M2 5H15M2 11H9M2 17H5M10 21L11 16 20 7 23 10 14 19Z'),
 ('start-here-kde-plasma',blue,'M10 3L20 12 10 21M4 6h1M3 12h1M5 18h1'),
 ('preferences-desktop-emoticons',gold,'M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M8 9v1M16 9v1M7 14Q12 21 17 14'),
 ('nuvio com-nuvio-app-MainKt com.nuvio.media.desktop com.nuvio.media',mauve,'M4 20V4L20 20V4'),
 ('org.gnome.World.Secrets',teal,'M12 9a5 5 0 1 1-5-5a5 5 0 0 1 5 5ZM11 12L20 21M15 16L18 13M18 19L21 16'),
 ('com.vysp3r.ProtonPlus',blue,'M3 19L10 4 14 12H7M17 12V22M12 17H22'),
 ('com.rustdesk.RustDesk',teal,'M2 4H22V20H2ZM6 12H18M9 9L6 12 9 15M15 9L18 12 15 15'),
 ('onlinefix-linux-launcher',sage,'M4 20L14 10M13 11Q10 3 18 2L15 6 18 9 22 6Q21 14 13 11ZM5 4L9 8M15 15L21 21')]:
    emit('Applications',names,tile(c,d))
emit('Applications','hwinfo kinfocenter',dot(12,12,10,blue)+dot(12,7,1.3,ink)+line('M10 11H12V17M10 17H14',ink,2))
emit('Applications','nvidia-settings',badge(sage,line('M4 12Q12 2 20 12Q12 22 6 12Q12 6 16 12Q12 16 10 12H12',ink,1.6)))
emit('Applications','org.vinegarhq.Sober',badge(mauve,fill('M7 4L20 7 17 20 4 17Z',ink)+fill('M10.5 9.5L14.5 10.5 13.5 14.5 9.5 13.5Z',mauve)))
emit('Applications','net.pcsx2.PCSX2',badge(blue,line('M5 16L9 8 13 16ZM15 9L20 14M20 9L15 14',ink,1.6)))
emit('Applications','tidal TIDAL',badge(silver,''.join(fill(f'M{x} {y-2.6}l2.6 2.6-2.6 2.6-2.6-2.6Z',ink) for x,y in [(6.6,10),(12,10),(17.4,10),(12,15.4)])))

for names,d in [
 ('applications-all','M3 3H9V9H3ZM15 3H21V9H15ZM3 15H9V21H3ZM15 15H21V21H15Z'),
 ('applications-internet applications-network','M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M2 12H22M12 2Q3 12 12 22Q21 12 12 2'),
 ('help-about help-browser','M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M8 9a4 3.5 0 1 1 6 3L12 13V14M12 18v.1'),
 ('applications-development',code),('applications-system',screen),('applications-graphics',photo),
 ('applications-office',doc),('applications-multimedia',music),('applications-games',pad),
 ('applications-other','M4 12h.2M12 12h.2M20 12h.2'),
 ('applications-utilities applications-accessories','M4 20L14 10M13 11Q10 3 18 2L15 6 18 9 22 6Q21 14 13 11ZM5 4L9 8M15 15L21 21')]:
    emit('Categories',' '.join(n+'-symbolic' for n in names.split()),line(d,'#dedbd5',2))

# Compact silhouettes for the System Settings sidebar.
grid='M3 3H10V10H3ZM14 3H21V10H14ZM3 14H10V21H3ZM14 14H21V21H14Z'
key='M3 5H21V19H3ZM6 9h1m4 0h1m4 0h1M7 15H17'
world='M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M2 12H22M12 2Q3 12 12 22Q21 12 12 2'
person='M16 7a4 4 0 1 1-8 0a4 4 0 1 1 8 0M4 21a8 7 0 0 1 16 0'
win='M2 4H22V20H2ZM2 9H22M6 6.5h.2'
cursor='M5 2L20 13 13 14 17 21 13 22 10 15 5 20Z'
power='M12 2V11M7 5a9 9 0 1 0 10 0'
glass='M16 10a6 6 0 1 1-12 0a6 6 0 1 1 12 0M15 15L21 21'
bell='M4 17H20L18 13V9a6 6 0 0 0-12 0V13ZM10 21H14'
spark='M11 3L13 10 20 12 13 14 11 21 9 14 2 12 9 10ZM19 2V7M16.5 4.5H21.5'
for names,c,d in [
 ('theme-global',gold,'M2 8L12 3 22 8 12 13ZM2 13L12 18 22 13M2 17L12 22 22 17'),
 ('color',clay,'M12 3a9 9 0 1 0 0 18Q15 21 13 17T18 14Q23 14 20 8Q18 3 12 3ZM7 11h.4M11 7h.4M16 8h.4'),
 ('theme-applications',blue,win+'M6 13H11M6 16H15'),
 ('plasma-theme',teal,'M3 3H21V21H3ZM3 16H21M7 18.5h1'),
 ('theme-windowdecorations',mauve,win+'M15 6.5H18'),
 ('icons',sage,grid),('cursors',silver,cursor),
 ('font',gold,'M3 20L10 3 17 20M6 14H14M18 10H22M20 10V20'),
 ('font-installer',gold,'M2 19L8 4 14 19M5 13H11M15 8H22M18.5 4V12'),
 ('notification-bell',gold,bell),('sound',teal,'M3 9H7L12 4V20L7 15H3ZM16 8Q20 12 16 16M19 5Q25 12 19 19'),
 ('display',blue,screen),('display-randr',blue,screen+'M6 8H12M6 8V13'),
 ('wallpaper',sage,photo+'M2 3H22V21H2Z'),('gaming',mauve,pad),
 ('keyboard :input-keyboard',silver,key),('keyboard-shortcut',gold,'M8 8H16V16H8ZM8 8H5a3 3 0 1 1 3-3ZM16 8V5a3 3 0 1 1 3 3ZM16 16H19a3 3 0 1 1-3 3ZM8 16V19a3 3 0 1 1-3-3Z'),
 ('mouse',blue,'M5 10a7 7 0 0 1 14 0V14a7 7 0 0 1-14 0ZM12 3V9'),
 ('touchpad',teal,'M2 4H22V20H2ZM2 15H22M12 15V20'),
 ('tablet',mauve,'M3 4H12M3 4V21H20V13M8 16L9 12 19 2 22 5 12 15Z'),
 ('touchscreen',gold,'M8 15V8a2 2 0 0 1 4 0V12L20 14 18 22H9L4 15ZM4 9a6 6 0 0 1 12 0'),
 ('locale',sage,world),('user-password',clay,lock),('effects',mauve,spark),
 ('animations',teal,'M8 4L21 12 8 20ZM2 8H4M2 12H5M2 16H4'),
 ('accessibility',teal,'M14 4a2 2 0 1 1-4 0a2 2 0 1 1 4 0M3 8L12 10 21 8M12 10V14L6 22M12 14L18 22'),
 ('activities',sage,'M2 4H10V20H2ZM14 4H22V10H14ZM14 14H22V20H14Z'),
 ('virtual',blue,'M2 5H15V15H2ZM9 15V20H22V10H15'),
 ('baloo',gold,glass+'M8 10H12'),('feedback',teal,'M3 4H21V17H11L6 21V17H3ZM7 9H17M7 13H13'),
 ('filetype-association',silver,doc),('default-applications',sage,win+'M8 14L11 17 16 12'),
 ('thunderbolt',gold,'M14 2L4 14H11L10 22 20 9H13Z'),
 (':preferences-system-login',teal,'M11 3H21V21H11M2 12H15M10 7L15 12 10 17'),
 (':preferences-system-users',sage,person),(':preferences-online-accounts',mauve,cloud),
 (':preferences-system-splash',gold,screen+'M12 7V14M8 10H16'),
 (':preferences-system-windows',blue,win),(':preferences-system-windows-actions',gold,win+'M10 12L17 16 14 17 12 21Z'),
 (':preferences-system-tabbox',teal,'M2 7H7V17H2ZM10 4H21V20H10Z'),
 (':preferences-system-power-management',sage,power),
 (':preferences-system-bluetooth',blue,'M5 6L17 17 11 22V2L17 7 5 18'),
 (':preferences-system-network',teal,world),(':preferences-system-network-remote',mauve,screen+'M8 10H16M13 7L16 10 13 13'),
 (':preferences-system-network-connection',blue,'M7 14L4 11 10 5 16 11 10 17ZM12 7L16 3M15 10L19 6M7 14L2 19'),
 (':preferences-system-network-proxy',gold,'M3 7H21L17 3M21 17H3L7 21'),
 (':preferences-system-session-services',silver,sliders+'M7 2V8M16 9V15M9 16V22'),
 (':preferences-security',sage,'M12 2L21 6Q21 18 12 22Q3 18 3 6ZM8 12L11 15 16 9'),
 (':preferences-smart-status',teal,drive+'M9 10H15'),
 (':preferences-devices-printer',silver,'M6 9V3H18V9M6 17H2V9H22V17H18M6 14H18V21H6Z'),
 (':preferences-web-browser-shortcuts',blue,glass+'M10 8V12M8 10H12'),
 (':krunner :plasma-search',silver,glass),(':system-run',sage,term),
 (':ktip',gold,'M9 17Q9 15 6 12a7 7 0 1 1 12 0Q15 15 15 17ZM10 21H14'),
 (':lighttable',sage,photo),(':input-keyboard-virtual',teal,key+'M10 22H14'),
 (':network-wireless-hotspot',teal,'M12 12h.2M8 7Q3 12 8 17M16 7Q21 12 16 17M5 4Q-2 12 5 20M19 4Q26 12 19 20'),
 (':redshift-status-on',clay,'M12 2A10 10 0 1 0 22 12Q11 14 12 2Z'),
 (':system-software-update',sage,down),(':tools-check-spelling',blue,'M2 16L8 3 14 16M5 11H11M12 18L15 21 22 13'),
 (':xorg',silver,'M4 3L19 21M20 3L5 21')]:
    emit('Applications',' '.join(n[1:] if n.startswith(':') else 'preferences-desktop-'+n for n in names.split()),tile(c,d))

for names,d in [
 ('system-log-out','M12 3H3V21H12M9 12H22M17 7L22 12 17 17'),
 ('system-shutdown',power),('system-lock-screen',lock),('system-reboot','M5 8A9 9 0 1 1 4 15M5 2V8H11'),
 ('window-minimize','M4 18H20'),('window-maximize','M4 4H20V20H4Z'),('window-restore','M3 8H16V21H3ZM8 5V3H21V16H19'),
 ('document-save','M3 3H17L21 7V21H3ZM8 3V9H16V3M8 21V14H16V21'),
 ('edit-undo','M9 4L3 10 9 16M3 10H14Q21 10 21 19'),
 ('edit-redo','M15 4L21 10 15 16M21 10H10Q3 10 3 19'),
 ('zoom-in',glass+'M10 7V13M7 10H13'),('zoom-out',glass+'M7 10H13'),
 ('dialog-ok object-select','M3 12L9 18 21 5'),('view-fullscreen','M3 9V3H9M15 3H21V9M21 15V21H15M9 21H3V15')]:
    emit('Actions',names+' '+' '.join(n+'-symbolic' for n in names.split()),line(d))
emit('Status','emblem-music-symbolic',line(music))
emit('Status','network-wired-symbolic',line('M19 12a7 7 0 1 1-14 0a7 7 0 1 1 14 0M5 12H19M12 5C8 8 8 16 12 19C16 16 16 8 12 5Z','#dedbd5',1.05))
emit('Status','network-wireless-symbolic',line('M2 8Q12 0 22 8M5 12Q12 6 19 12M8 16Q12 12 16 16M12 20v.1'))
emit('Actions','fern-peek','<rect x="17" y="1" width="1" height="22" fill="#c5bfb5" opacity=".8"/>')
index='[Icon Theme]\nName=Fern\nComment=Pewter, Autumn and Etched\nFollowsColorScheme=true\nInherits=BlossomUI,breeze,hicolor\nDirectories='+','.join(contexts)+'\n'
for group in contexts:
    size=24 if group in ('Actions','Status') else 64
    index+=f'\n[{group}]\nSize={size}\nType=Scalable\nMinSize=12\nMaxSize=512\nContext={group}\n'
(root/'index.theme').write_text(index)
