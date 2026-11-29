# DAZN icon library (Figma "Icons") — catalogue

Source: Figma file `2qQCvUKg7nRv5Ida0sUK03` ("Icons"). Catalogued read-only on 2026-11-29.
Purpose: find an icon by name and export it as SVG for the HTML prototype.

## 1. How the library is organised

### Pages

| Page | Page id | Content |
|---|---|---|
| 💪 Actions & Content | `13808:1481` | Main UI icons. Sections **Features** (16), **Social** (13 + `spinner`), **Actions** (81), plus a `playground` section (WIP) |
| ⚽ Sports | `16033:54130` | Section **All sports** (49). Sections "New Kayo icons", "Cricket", "Rugby national league", "Australian rules" and "kayo missing icons" hold plain frames (Kayo brand / drafts), not components. `playground/for review` holds 4 unreleased sets |
| ▶️ Player & Streaming | `16033:54131` | Sections **Player actions** (23 + 3 loose sets) and **Player controls** (8), plus `Playground` |
| 📕 Navigation | `16033:54132` | Sections **Navigation** (18), **Binge** (9), **League 1 Nav icons** (6), plus `Playground` |
| 🤩 FanZone | `16686:93` | Section **Save**: 5 FanZone-specific sets + 5 loose components |
| 📍 Spot icons | `16901:56244` | Large illustrative "spot" frames (enable-notifications, special-offer, Unavailable region/general). **Not components** |
| ✅ Validation, 🟨 Empty States, ---- , 🌅 Thumbnail | — | Empty or cover only |
| ⚽️ Playground | `13838:1878` | Working area, test components ("⛔ don't touch"), WIP. **Do not use** |
| 🪦 Archive | `12078:5692` | Archived icons. **Do not use** |

Totals: **253 component sets** on the library pages (Actions & Content 111, Sports 53, Player & Streaming 35, Navigation 33, FanZone 5) plus a few loose components. Production (excluding playground/review sections): **231 component sets + 6 loose components** (Features 16, Social 13 + spinner, Actions 81, Sports 49, Player actions 26, Player controls 8, Navigation 18, Binge 9, League 1 nav 6, FanZone 5 + 5).

### Naming convention

- No strict `ic-` prefix. Names are lowercase kebab-case, often `category-thing`:
  `action-*` (player / generic actions), `sports-*`, `devices-*`, `settings-*`, `interface-*`, `semantic-*`, `binge-*`, `chevron-<dir>-<large|medium>`, `close-<small|medium>`.
- Naming is inconsistent in places: spaces (`need help`, `3dots vertical`, `settings-more of DAZN`), capitals (`Comment`, `Playlist`, `Sports-chess`, `4K`), a bare `!` (the warning icon), typos (`sports-pwerboating`). Search loosely.
- Names starting with `.` (e.g. `.archived-lacrosse`, `.Binge-ico_*`) are private/hidden components.

### Sizes (variants)

- Almost every icon is a **component set** with a `Size` variant property: **16, 20, 24, 32, 48 px** (value written `Size=24px`). Property name varies (`Size`, `size`, `sizes`, `Property 1`).
- The 24px variant is the canonical design size. Each size is separately drawn (not just scaled), so export the size you need.
- Player controls use device-specific sizes: `80px (tv-player)`, `40px (mobile-player)`/`40 (Desktop)`, `36px (mbl)`, plus 24/32/48.
- A few sets have unnamed extra variants (`Size4`, `Size6`, `Size7`) — ignore those.

### Style variants

- `Style=Outlined|Filled` (or `Outline|Filled`): like, save, follow, reminder, action-subtitles, action-cast, action-close-circle, action-check-circle.
- `state=empty|full`: thumb-up, thumb-down, upper-case. `filled=no|yes`: multi-cam. `Fill=False|True`: closed-caption.
- `State=on|off|conflict`: autoplay. `State=Unselected|Selected`: for-you. `Active=False|True`: Multi-cam.
- Otherwise there is one style: a ~2px outline look (stroke-width 1.8–2, round caps/joins), some icons drawn as outlined fills.

### Colour handling

- Icons are **single-colour**. Default colour is `#F9FAFA` (near white, for DAZN's dark UI), bound to the variable `semantic/base/border/full-color/max` (most icons) or `semantic/base/text/default`. A few default to grey `#B3B9BB` (`semantic/base/text/subtle`), e.g. `no-pre-roll-ads`, `plan-renewal`.
- About 104 of 232 checked sets use **strokes** (not outlined), the rest use **fills**. Exported SVG has hard-coded `fill="#F9FAFA"` and/or `stroke="#F9FAFA"`. Replace every `fill="#xxxxxx"` and `stroke="#xxxxxx"` (leave `fill="none"`) with `currentColor` and the icon follows CSS `color`. Strokes scale correctly with the viewBox.
- Multi-colour exceptions (check before recolouring): `4K`, `noAd` (white text + knock-out), `payment-cvv`, `cellular-data-save`, `wifi-data-save`, `interface-DAZN`, `sports-athletics`, `sports-poker`, `sports-live tv` (red dot `#D12424`), `highlights`, `action-skip-back/forward` (number text), `for-you` (gradient when selected), `binge-BingeLists`, `binge-trailers`, `save`, `Comment` (grey mask layer, exports fine as-is).
- Export recipe (read-only Plugin API via `use_figma`):
  ```js
  const v = await figma.getNodeByIdAsync('<24px variant id>');
  let svg = await v.exportAsync({ format: 'SVG_STRING' });
  svg = svg.replace(/(fill|stroke)="#[0-9A-Fa-f]{3,6}"/g, '$1="currentColor"');
  ```

### Component descriptions

Hardly any components have descriptions. The only ones: `table` ("Trophy leaderboard"), `action-play` ("Player controls (mobile/desktop player)" / "(TV player)" / "Standard button icon" for 24px), `play-next` ("Standard button icon"), `Pin` ("trash, remove" — looks wrong). The "Meaning" column below is inferred from the name and artwork.

## 2. Icon table

Columns: **Set id** = component set node id; **24px id** = the 24px (default/outlined/off) variant node id to export; **Sizes** in px (all have 16/20/24/32/48 unless noted).

### Features (Actions & Content › Features)

| Name | Set id | 24px id | Sizes / variants | Meaning |
|---|---|---|---|---|
| multiple-locations | 16257:631 | 16257:630 | std | several locations / regions |
| hdr | 16257:665 | 16257:664 | std | HDR quality badge |
| fhd | 16257:741 | 16257:740 | std | Full HD badge |
| hd | 16260:30 | 16260:29 | std | HD badge |
| multiview | 16260:157 | 16260:155 | std | watch several streams |
| dolby-sound | 16260:198 | 16260:197 | std | Dolby audio |
| broadcast | 16260:281 | 16260:280 | std | broadcast / live signal |
| discount | 16265:635 | 16265:634 | std | discount, offer, % |
| ticket | 16315:140 | 16315:139 | std | ticket, PPV event |
| alternate-feeds | 16347:658 | 16347:657 | std | alternative commentary/feeds |
| no-pre-roll-ads | 16574:52 | 16574:57 | std (grey) | no ads before video (megaphone struck) |
| pre-roll-ads | 16574:63 | 16574:68 | std (grey) | ads before video |
| plan-renewal | 17639:56897 | 17639:56893 | std (grey) | subscription renewal (calendar + arrow) |
| 4K | 18194:219 | 18194:220 | std, multi-colour | 4K quality |
| noAd | 18194:263 | 18194:264 | std, multi-colour | ad-free (AD struck through) |
| Shield-checkmark | 20315:1165 | 20315:1209 | std | secure, verified, protection |

### Social (Actions & Content › Social)

| Name | Set id | 24px id | Sizes / variants | Meaning |
|---|---|---|---|---|
| like | 13838:2708 | 13838:2707 | std; Style Outlined/Filled | like, heart |
| save | 13838:2737 | 13838:2735 | std; Style Outlined/Filled | save, bookmark |
| follow | 13838:2747 | 13838:2746 | std; Style Outline/Filled | follow (team/competition) |
| reminder | 13843:1619 | 13843:1617 | std; Style Outline/Filled | reminder, bell |
| share | 13843:1624 | 13843:1622 | std | share |
| download | 13856:37048 | 13856:37047 | std | download |
| action-upload | 14625:53922 | 14625:53918 | std | upload |
| locked | 21279:115 | 21279:120 | std | locked, padlock |
| fire | 21284:1045 | 21284:1060 | std | hot, trending, streak |
| value | 21284:1127 | 21284:1132 | std | value, price |
| diamond | 21284:1091 | 21284:1096 | std | premium, VIP |
| 3dots-icons | 16058:54764 | 16058:54779 | type=downloading/downloaded/download-spinner | download state indicators |
| Comment | 21255:41518 | 21255:41523 | std | chat, comments, messages (two bubbles) |
| spinner (component) | 20763:42986 | — | 24 only | loading spinner |

### Actions (Actions & Content › Actions)

| Name | Set id | 24px id | Sizes / variants | Meaning |
|---|---|---|---|---|
| upper-case | 17169:391 | 17169:396 | std; state empty/full | keyboard shift / caps |
| action-edit | 14077:6949 | 14077:6948 | std | edit, pencil |
| action-edit-filled | 20658:351 | 20658:347 | std | edit (filled) |
| password-hide | 14077:6955 | 14077:6954 | std | hide password (eye off) |
| password-unhide | 14096:7657 | 14096:7656 | std | show password (eye) |
| semantic-locked-content | 14086:9035 | 14086:9034 | std | locked content (closed padlock) |
| semantic-locked-content | 14086:9041 | 14086:9040 | std | unlocked content (open padlock) — duplicate name |
| payment-card | 14166:21139 | 14166:21138 | std | credit card |
| payment-cvv | 14166:21151 | 14166:21149 | std, multi-colour | card CVV |
| need help | 14166:21157 | 14166:21155 | std | support, contact us (speech bubbles) |
| wifi | 14034:7528 | 14034:7534 | std | wifi, connection |
| knobs | 14034:7549 | 14034:7557 | std | settings, filters, sliders |
| language | 14034:7731 | 14034:7739 | std | language, globe |
| user-privacy | 14034:7774 | 14034:7779 | std | privacy |
| user-account | 14034:7791 | 14034:7795 | std | account, profile |
| settings-current location | 14034:7827 | 14034:7831 | std | current location |
| scores-notification | 14034:7840 | 14034:7846 | std | score alerts |
| settings-more of DAZN | 14034:7863 | 14034:7869 | std | more DAZN products |
| settings-home location | 14034:7884 | 14034:7889 | std | home location |
| face-id | 14155:10192 | 14155:10191 | std | Face ID / biometrics |
| cellular-data-save | 14155:10334 | 14155:10333 | std, multi-colour | mobile data saver |
| wifi-data-save | 14155:10420 | 14155:10419 | std, multi-colour | wifi data saver |
| delete-text | 17169:79 | 17169:80 | std | keyboard backspace |
| space | 17175:183 | 17175:184 | std | keyboard space |
| devices-mobile | 14166:51866 | 14166:51865 | std | phone |
| devices-tablet | 14166:51872 | 14166:51871 | std | tablet |
| devices-desktop | 14166:51878 | 14166:51877 | std | desktop / laptop |
| devices-TV | 14166:51884 | 14166:51883 | std | TV |
| devices-smart | 14166:52976 | 14166:52975 | std | smart device / console |
| devices-device-switch-v1 | 16257:407 | 16257:406 | std | switch device |
| settings-order | 14212:264112 | 14212:264111 | std | orders, purchases |
| settings-gift | 14212:264118 | 16270:67 | std | gift, gift card |
| interface-DAZN | 14274:53951 | 14274:53950 | std, multi-colour | DAZN logo mark |
| speedtest | 14579:53863 | 14579:53860 | std | connection speed test, gauge |
| copy-text | 16051:54047 | 16051:54067 | std | copy (duplicate of 20828:314) |
| copy-text | 20828:314 | 20828:317 | std | copy |
| logout | 16118:117300 | 16118:117305 | std | sign out |
| login | 16790:93 | 16790:98 | std | sign in |
| info | 16486:192 | 16486:191 | std | information (i in circle) |
| ! | 17978:466 | 17978:467 | std | warning, alert, error (! in circle) |
| autoplay | 16603:56505 | 16603:56500 | std; State on/off/conflict | autoplay toggle |
| delete | 17141:56252 | 17141:56251 | std | delete, trash |
| photo | 17743:59412 | 17743:59411 | std | camera, take photo |
| image | 17743:59502 | 17743:59501 | std | image, gallery |
| multi-cam | 20825:443 | 20825:442 | std; filled no/yes | multiple cameras |
| Multi-cam | 20828:41683 | 20828:41682 | std; Active False/True | multiple cameras (alt. drawing) |
| placeholder | 17216:56175 | 17216:56170 | std | generic placeholder |
| rotate-screen | 20576:1338 | 20576:1337 | std | rotate device |
| 3dots horizontal | 14047:8110 | 14047:8106 | 16/20/24/48 (+Size4) | more, overflow menu |
| 3dots vertical | 20351:287 | 20351:286 | std | more, kebab menu |
| chevron-right-large | 14047:8116 | 14047:8112 | std | next, forward |
| chevron-left-large | 14047:8122 | 14047:8118 | std | back, previous |
| chevron-down-large | 14047:8129 | 14047:8124 | std | expand, dropdown |
| chevron-up-large | 14047:8135 | 14047:8132 | std | collapse |
| chevron-left-medium | 14070:7092 | 14070:7091 | std | back (medium) |
| chevron-left-medium | 14070:7098 | 14070:7097 | std | **actually points right** (misnamed duplicate) |
| chevron-up-medium | 14070:7108 | 14070:7107 | std | collapse (medium) |
| chevron-down-medium | 14075:7114 | 14075:7113 | std | expand (medium) |
| check | 14047:8141 | 14047:8138 | std | tick, done, confirm |
| close-medium | 14047:8147 | 14047:8143 | std (+Size6/7) | close, cross, dismiss |
| close-small | 16857:57067 | 16857:57066 | std | small close / clear input |
| search | 14047:8153 | 14047:8148 | std | search, magnifier |
| interface-video | 14055:6957 | 14055:6954 | std | video (duplicate of 20828:298) |
| interface-video | 20828:298 | 20828:302 | std | video, camera |
| upgrade | 14212:111030 | 14212:111029 | std | upgrade plan |
| interface-mail | 14212:254914 | 14212:254913 | std | email |
| tv-profile | 14274:53834 | 14274:53833 | std | TV profile |
| avatar | 21315:46 | 21315:47 | std | user avatar |
| hamburger-menu | 21315:100 | 21315:101 | std | menu |
| Playlist | 14425:53866 | 14425:53865 | std | playlist, queue |
| feedback | 14489:53888 | 14489:53884 | std | feedback (single speech bubble) |
| thumb-down | 14496:54152 | 14496:54150 | std; state empty/full | dislike |
| thumb-up | 14496:54158 | 14496:54156 | std; state empty/full | like, approve |
| interface-clock | 14579:54003 | 14579:54001 | std | clock, time, timer, duration |
| content | 14579:54009 | 14579:54006 | std | content library (stacked cards) |
| filter-catch up | 16603:55800 | 16603:55799 | std | catch-up / replay filter |
| remove | 16878:56746 | 16878:56745 | std | minus, remove |
| add | 16878:56896 | 16878:56895 | std | plus, add |
| add-small | 16878:56902 | 16878:56901 | std | small plus |
| location | 17047:56179 | 17047:56178 | std | location pin |
| redirect-link | 20738:41683 | 20738:41679 | std | external link |

### Sports (Sports › All sports)

All std sizes. Name → set id / 24px id.

| Name | Set id | 24px id |
|---|---|---|
| sports-american football | 14034:12843 | 14034:12840 |
| sports-athletics | 14079:6960 | 14079:6959 |
| sports-baseball | 14034:12837 | 14034:12834 |
| sports-basketball | 14034:12831 | 14034:12828 |
| sports-boxing | 14034:13284 | 14034:13280 |
| Sports-chess | 14166:21397 | 14166:21396 |
| sports-commonwealth-sports | 21704:759 | 21704:756 |
| sports-cricket | 14034:12923 | 14034:12922 |
| Sports-cycling | 14166:21391 | 14166:21390 |
| sports-cycling-bmx | 21113:808 | 21113:805 |
| sports-darts | 14034:13266 | 14034:13263 |
| sports-entertainment | 14034:12849 | 14034:12846 |
| sports-Equestrian sports | 14472:53886 | 14472:53885 |
| sports-esports | 14034:13260 | 14034:13257 |
| sports-eurosport | 21268:42320 | 21268:42317 |
| sports-extreme sports | 14034:13254 | 14034:13250 |
| sports-figure-skating | 20982:768 | 20982:766 |
| sports-films & shows | 14034:13248 | 14034:13246 |
| sports-fishing | 14472:53989 | 14472:53988 |
| sports-fitness | 14034:13201 | 14034:13198 |
| sports-football | 14034:13195 | 14034:13192 |
| sports-golf | 14034:13129 | 14034:13127 |
| Sports-handball | 14166:21385 | 14166:21384 |
| sports-ice hockey | 17608:145 | 17608:146 |
| sports-kickboxing | 14034:13047 | 14034:13043 |
| sports-lacrosse | 18096:328 | 18096:325 |
| sports-live tv | 16604:56660 | 16604:56659 |
| sports-mma | 14034:13035 | 14034:13031 |
| sports-motorsports | 14034:13029 | 14034:13025 |
| sports-muay thai | 17773:395 | 17773:404 |
| sports-multisport | 14034:13023 | 14034:13019 |
| sports-NFL | 14034:13017 | 14034:13014 |
| sports-padel | 14034:12971 | 14034:12967 |
| sports-poker | 14166:21373 | 14166:21372 |
| sports-pwerboating (powerboating) | 14034:12855 | 14034:12854 |
| sports-pwerboating (identical duplicate) | 17604:128 | 17604:129 |
| sports-racket-sports | 22035:776 | 22035:773 |
| sports-rugby | 14034:12941 | 14034:12939 |
| sports-snooker | 14034:12959 | 14034:12955 |
| sports-softball | 21489:737 | 21489:746 |
| sports-sports business | 14034:12953 | 14034:12949 |
| sports-squash | 22104:939 | 22104:936 |
| sports-table-tennis | 21958:837 | 21958:834 |
| sports-tennis | 14034:12947 | 14034:12943 |
| sports-triathlon | 14034:12935 | 14034:12930 |
| sports-volleyball | 14034:12929 | 14034:12926 |
| sports-water-sports | 21989:845 | 21989:843 |
| sports-winter sports | 14034:12867 | 14034:12863 |
| Sports-wrestling | 14034:12861 | 14034:12858 |

Under review (do not use yet): `sports-touch football` ×3 (18125:915, 18125:967, 18125:990), `sports-curling` (18186:908).

### Player actions (Player & Streaming › Player actions)

| Name | Set id | 24px id | Sizes / variants | Meaning |
|---|---|---|---|---|
| action-more-video | 13880:1972 | 13880:1971 | std | more videos |
| action-full-screen | 13880:2009 | 13880:2008 | std | enter full screen |
| action-minimize-screen | 13880:2137 | 13880:2136 | std | exit full screen |
| action-subtitles | 13880:2452 | 13880:2451 | std; Style Outlined/Filled | subtitles |
| action-cast | 13892:1950 | 13892:1949 | std; Style Outlined/Filled | Chromecast / cast |
| action-airplay | 21574:211 | 21574:212 | std; Outlined | AirPlay |
| action-pip | 21575:386 | 21575:387 | std; Outlined | picture-in-picture |
| action-help | 13898:4483 | 13898:4480 | std | help, question mark in circle |
| action-swipe-up | 13898:4526 | 13898:4525 | std | swipe up hint |
| action-close-circle | 13984:7418 | 13984:7417 | std; Style Outlined/Filled | close / cancel in circle |
| action-check-circle | 14054:7979 | 14054:7978 | std; Style Outlined/Filled | success, done in circle |
| action-play-circle | 14054:8044 | 14054:8043 | std | play in circle |
| semantic-connection | 14068:6954 | 14068:6953 | std | connection / signal (wifi arcs, stroke) |
| semantic-turnoff | 14068:6989 | 14068:6988 | std | power off |
| action-volume | 14166:21246 | 14166:21245 | std | volume on |
| action-mute | 14166:21235 | 14166:21234 | std | mute |
| key-moments | 17244:56249 | 17244:56250 | 16/20/24/30/32/48 | key moments, timeline markers |
| Pop-out-player | 17332:308 | 17332:305 | std | pop out player (duplicate: 21574:140) |
| Pop-back-player | 17340:56185 | 17340:56195 | std | dock player back |
| Expand-multiview | 17364:224 | 17364:237 | std | expand multiview (duplicate: 21118:91) |
| Playback speed | 17340:56464 | 17340:56461 | std | playback speed |
| highlights | 20636:366 | 20636:367 | std, multi-colour | highlights |
| closed-caption | 20183:311 | 20183:307 | Width 16/20/24/30/32/48; Fill False/True | CC |
| audio | 20185:504 | 20185:523 | Width 16/20/24/30/32/48 | audio track |

### Player controls (Player & Streaming › Player controls)

| Name | Set id | 24px id | Sizes |
|---|---|---|---|
| action-play | 14086:7019 | 14138:9939 | 24/32/48, 40 (mobile-player), 80 (tv-player) |
| action-pause | 14086:7029 | 14356:54015 | 24/32/48, 40 (mbl), 80 (tv) |
| action-stop | 14086:7037 | 14356:54018 | 24/32/48, 40 (mbl), 80 (tv) |
| action-skip-back | 14086:8915 | 14356:53986 | 24/32, 36 (mbl), 40 (Desktop), 80 (tv) — multi-colour (seconds label) |
| action-skip-forward | 14086:8918 | 14356:53982 | as above |
| action-back to live | 20213:91 | 20213:345 (smallest available) | 20/32, 36 (mbl), 40 (Desktop) |
| action-replay | 17581:116 | 17581:125 | 16/20/24/30/32, 36/40/80 — replay / refresh / retry (circular arrow) |
| play-next | 17581:77 | 17581:87 | 24/30/32 |

### Navigation (Navigation › Navigation)

| Name | Set id | 24px id | Notes |
|---|---|---|---|
| home | 14184:17604 | 14184:17603 | home tab |
| scores | 14184:17610 | 14184:17609 | scores |
| for-you | 14184:17616 | 14212:103726 | State Unselected/Selected (gradient) |
| schedule | 14184:17622 | 14184:17621 | schedule, calendar |
| live-tv | 14184:17628 | 14184:17627 | live TV |
| settings | 14184:17634 | 14184:17633 | settings cog (16/24/32/48) |
| bet | 14184:17640 | 14184:17639 | betting |
| stats | 14184:17646 | 14184:17645 | statistics |
| menu | 14184:17673 | 14184:17672 | menu |
| highlights | 14138:9818 | 14138:9817 | highlights |
| table | 14138:9962 | 14138:9959 | league table, "Trophy leaderboard" |
| ranking | 14138:9968 | 14138:9967 | ranking |
| teams | 14138:9974 | 14138:9973 | teams |
| archive | 14138:9980 | 14138:9979 | archive, history (counter-clockwise clock) |
| knockout | 14138:9986 | 14138:9985 | knockout bracket |
| social | 14138:9992 | 14138:9991 | social, hashtag (#) |
| news | 14138:10120 | 14138:10119 | news, article, document with dot |
| user-circle | 16118:747 | 16118:752 | user / profile |

### Binge (Navigation › Binge)

| Name | Set id | 24px id | Sizes |
|---|---|---|---|
| binge-BingeLists | 20232:1024 | 20232:1021 | std, multi-colour |
| binge-Live | 20232:1030 | 20232:1027 | std |
| binge-Movies | 20232:1036 | 20232:1034 | std |
| binge-Sports | 22021:760 | 22021:765 | std |
| binge-Shows | 20232:1042 | 20232:1039 | std |
| binge-All results | 20241:43138 | 20241:43139 | 20/24/32/48 |
| binge-collection | 20241:43147 | 20241:43148 (no 24) | 20/32 |
| binge-trailers | 20241:43154 | 20241:43159 | 20/24/32, multi-colour |
| binge-reel | 20241:43166 | 20241:43167 | 20/24/32 |

### League 1 nav (Navigation › League 1 Nav icons)

| Name | Set id | 24px id |
|---|---|---|
| league-3 | 21625:737 | 21625:738 |
| Documentaries & Series | 21631:853 | 21631:854 |
| Inside | 21634:8904 | 21634:8905 |
| Features & Interviews | 21632:8616 | 21632:8623 |
| Special Events | 21637:50642 | 21637:50639 |
| Archives | 21640:50763 | 21640:50760 |

### FanZone (FanZone › Save)

| Name | Id | Variants | Meaning |
|---|---|---|---|
| FanZone alert icons | 21015:777 (first variant 21015:778) | `what alert?` = FanZone, Coins, Engage Break, Games, General, Leaderboard, MPV, Poll, Prediction, Quiz, Share, fansBattle, Promotion, VAR, Trivia new, boxing | FanZone notification/alert glyphs |
| gift store icon items | 21015:942 | Size 32; Active Off/ON; style fill/line | gift store |
| Pin | 21015:846 | Unpinned / pinned | pin message |
| Send | 21015:889 | Active off/on | send message |
| loader circle new | 21015:916 | type 1–4; color Default-black/White | loader animation frames |
| icon mobile/select, icon mobile/default | 21421:286, 21421:291 | 24 | GIF & stickers picker |
| Predefined icon | 21421:131 | 24 | predefined messages |
| expand-panel/hover, expand-panel/default | 21424:216, 21424:221 | 24 | expand side panel (desktop fixture page) |

## 3. Deprecated / do not use

- **🪦 Archive page** (`12078:5692`): `binge-icons-avtar` (17794:57214), `.archived-lacrosse` (20395:732), `avatar` component (17744:57007), plus loose frames. Archived — use `avatar` (21315:46) and `sports-lacrosse` (18096:328) instead.
- **⚽️ Playground page** (`13838:1878`): working area. Section "test components - ⛔️⛔️⛔️ don't touch!⛔️⛔️⛔️", "expanded - WIP" sets (`settings-scores notification-expand`, `interface-video-expanded`, `action-volume-expand`, `action-stats-expand`, a 3rd `chevron-left-medium`), loose `action-pause/Size3` etc., `devices-device-switch-v2`, `feature-fhd`, `schedule-empty`, `.Binge-ico_*`. Not released.
- **`playground` sections inside library pages**: `locked` (21278:7) on Actions & Content (use 21279:115), `action-subtitles` (20183:92) on Player (use 13880:2452), `comments` (21176:1038, contains a visible keyline grid — do not export), Sports `playground/for review` (touch football ×3, curling).
- **Duplicates** (same name twice): `semantic-locked-content` (locked vs unlocked), `chevron-left-medium` (14070:7098 points right), `interface-video`, `copy-text`, `Expand-multiview`, `Pop-out-player`, `sports-pwerboating`, `multi-cam`/`Multi-cam`. Prefer the first id listed unless noted.
- Kayo sections on Sports page are another brand's drafts (frames, not components).
- No component carries an explicit "deprecated" description.

## 4. Test export — `assets/ds-icons/`

24px variant, all `fill`/`stroke` colours replaced with `currentColor`.

| Requested | File | Figma icon | Set id | Variant id exported |
|---|---|---|---|---|
| close / cross | `assets/ds-icons/close.svg` | close-medium | 14047:8147 | 14047:8143 |
| clock / timer | `assets/ds-icons/clock.svg` | interface-clock | 14579:54003 | 14579:54001 |
| refresh / retry | `assets/ds-icons/refresh.svg` | action-replay | 17581:116 | 17581:125 |
| help / question | `assets/ds-icons/help.svg` | action-help | 13898:4483 | 13898:4480 |
| info | `assets/ds-icons/info.svg` | info | 16486:192 | 16486:191 |
| warning / alert | `assets/ds-icons/warning.svg` | `!` | 17978:466 | 17978:467 |
| chat / message | `assets/ds-icons/chat.svg` | Comment | 21255:41518 | 21255:41523 |
| block / ban | — not exported | **No ban/prohibited icon in the library.** Closest slashed icons are ad-specific (`no-pre-roll-ads`, `noAd`). | | |
| book / guidelines | — not exported | **No book icon.** Closest: `news` (14138:10120, document) or `content` (14579:54009). | | |
| wifi-off / no connection | — not exported | **No wifi-off icon.** Only `wifi` (14034:7528) and `semantic-connection` (14068:6954), both "on". | | |

Alternatives if needed: `close-small` (16857:57067), `action-close-circle` (13984:7418), `need help` (14166:21157, support bubbles), `feedback` (14489:53888, single bubble), `autoplay` (16603:56505, circular arrow with play).
