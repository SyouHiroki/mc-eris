from tendies_builder import Layer, Spring, Wallpaper, validate

wp = Wallpaper("MC-ERIS", device="iphone")
W, H = wp.width, wp.height

# load assets
bg_img = wp.background.asset("bg.png", open("assets/bg.png", "rb").read())
decoration_img = wp.background.asset("decoration.png", open("assets/decoration.png", "rb").read())
mc_eric_img = wp.background.asset("mc_eric.png", open("assets/mc_eric.png", "rb").read())
sleepy_eris1_img = wp.background.asset("sleepy_eris1.png", open("assets/sleepy_eris1.png", "rb").read())
sleepy_eris2_img = wp.background.asset("sleepy_eris2.png", open("assets/sleepy_eris2.png", "rb").read())
zzz_img = wp.background.asset("zzz.png", open("assets/zzz.png", "rb").read())
take_out_img = wp.background.asset("take_out.png", open("assets/take_out.png", "rb").read())

# create layers
bg_layer = Layer("bg", (W, H), (W / 2, H / 2), image=bg_img)
decoration_layer = Layer("decoration", (W, H), (W / 2, H / 2), image=decoration_img)
mc_eric_layer = Layer("mc_eric", (W, H), (W / 2, H / 2), image=mc_eric_img)
sleepy_eris1_layer = Layer("sleepy_eris1", (W, H), (W / 2, H / 2), image=sleepy_eris1_img)
sleepy_eris2_layer = Layer("sleepy_eris2", (W, H), (W / 2, H / 2), image=sleepy_eris2_img)
zzz_layer = Layer("zzz", (W, H), (W / 2, H / 2), image=zzz_img)
take_out_layer = Layer("take_out", (W, H), (W / 2, H / 2), image=take_out_img)

# wallpaper background
wp.background.state(bg_layer, "opacity", 1, 1, 1)

# animation
# state：Locked / Unlock / Sleep
#
# at Locked
wp.background.state(mc_eric_layer, "transform.translation.y", 0, H, 0) # mc_eric move to bottom
wp.background.state(decoration_layer, "opacity", 1, 0, 1) # decoration disappear
#
# at Unlock
wp.background.state(sleepy_eris1_layer, "transform.translation.y", -H, 0, -H) # from top move to screen
wp.background.state(zzz_layer, "transform.translation.y", -H, 0, -H) # top move to screen
wp.background.state(sleepy_eris2_layer, "transform.translation.y", -H, 0, -H) # from top move to screen
wp.background.state(take_out_layer, "transform.translation.y", -H, 0, -H) # from top move to screen
#
# duration
duration_group = 10
duration_scale = 2
# loop1
loop_visible_first = (
    [1] * 10 +
    [0.9, 0.7, 0.4, 0.15, 0] +
    [0] * 10 +
    [0.15, 0.4, 0.7, 0.9]
)
sleepy_eris1_layer.loop("opacity", loop_visible_first, duration=duration_group)
zzz_layer.loop("opacity", loop_visible_first, duration=duration_group)
zzz_layer.loop("transform.scale.xy", [1.0, 1.05, 1.0], duration=duration_scale)
#
# loop2
loop_hidden_first = (
    [0] * 10 +
    [0.1, 0.3, 0.6, 0.85, 1] +      # loop1:(1 - x)
    [1] * 10 +
    [0.85, 0.6, 0.3, 0.1]           # loop1:(1 - x)
)
sleepy_eris2_layer.loop("opacity", loop_hidden_first, duration=duration_group)
take_out_layer.loop("opacity", loop_hidden_first, duration=duration_group)
take_out_layer.loop("transform.scale.xy", [1.0, 1.05, 1.0], duration=duration_scale)

# smooth transition
mc_eric_layer.transition = Spring.critical(stiffness=180)
sleepy_eris1_layer.transition = Spring.critical(stiffness=180)
zzz_layer.transition = Spring.critical(stiffness=180)

# layers order
wp.background.add(bg_layer)
wp.background.add(decoration_layer)
wp.background.add(mc_eric_layer)
wp.background.add(sleepy_eris1_layer)
wp.background.add(sleepy_eris2_layer)
wp.background.add(zzz_layer)
wp.background.add(take_out_layer)

wp.save("mc_eris.tendies")
print(validate("mc_eris.tendies", strict=True).text())