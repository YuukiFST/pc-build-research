# G-Sync & FreeSync: The Problems Nobody Talks About

- URL: https://www.youtube.com/watch?v=kfCP0ANSkj8
- Channel: Hardware Accent
- Date: 20261011
- Duration: 17 min
- Captions: pasted by the user from YouTube's transcript panel on 2026-11-27, after the download script hit HTTP 429 (`--lang en`). The panel text is YouTube's automatic captions; timestamps were shortened from the panel format ("0:055 seconds") to "0:05" and the text is unchanged. `transcript.srt` is built from the panel timestamps: each cue ends where the next starts, so cue ends are approximate.

---

Chapter 1: The VRR Problem Nobody Talks About
0:00 Hey guys, welcome to my channel. Let's talk about VRR. How to optimize your PC for free sync, G-Sync, variable refresh rate. This video is inspired by a
0:08 conversation I had with people smarter than me who show me results I thought are impossible. So, let's start from the
0:16 basic. I'm very lucky here because I'm at 100% GPU utilization, but I'm just barely above 100 FPS. Just barely. So,
0:25 let's trade those one or two FPS. Let's put 100 FPS. So slightly below that on rea tuner statistic server and I'm using
0:33 from MSI after button. It's a little bit easier this way. And I press enter and I'll just reset the number. And if you
0:42 wonder what settings I use this on the screen, you can copy those settings exactly. The only thing you need to adjust is the FPS itself.
0:51 So your PC can handle. Like I cannot handle 120 fps at 4K, but I barely can
0:57 do 100 FPS in that part of the game. And I can test I can flick the mouse and I
1:04 can even shout AM deep. Am deep. And look, no deep. No deep at all. And I've
1:11 got full AMD setup over here. Perfect 100 FPS. So I've got 100 FPS over here.
Chapter 2: How G-Sync & FreeSync Actually Work
1:18 And what my monitor is supposed to do, it's supposed to adjust the refresh rate to FPS. So my monitor is supposed to run
1:26 at 100 hertz. And let's start from the basic about VRR optimization. First, make sure it's even active. You check
1:35 this screen here, display advanced display, and check variable refresh rate and make sure it's supported. It can be say like that. You can see your wrench
1:43 that's my wrench or it can say for example supported by GPU and what you don't want to see that it's not supported pretty obviously and another
1:52 very important part very well known actually is very common knowledge that human eye cannot see more than 60 fps if
2:02 your monitor runs at 60 Hz. So, make sure it's at max refresh rate because ladies [clears throat] and gentlemen,
2:09 Windows absolutely loves you and very often sets your monitor at 60 Hz. And first, let me show you results I thought
2:17 were good. That my results I thought these are good. So, this is front edge sync that I was using a moment ago. And
2:24 this here, this is VRR data. Some monitor call it Hertz and that's the correct name. But most monitor call it
2:33 incorrectly FPS. This is not FPS. This is Hertz. Very often is the same thing but very often is very different than your actual FPS. So let's look at this.
2:44 As you see perfect 120 FPS, but it's not super perfect here. But I thought this
2:52 is perfect enough. I thought this is perfection. And guys, I did achieve better results, better VRR numbers, but
Chapter 3: Fixing Refresh Rate & FPS Desync
3:00 this was with a very heavy AMD frame rate target control. And the latency of
3:06 that limiter is very close to VSync. So, yes, I've got better numbers, but at a very heavy latency cost. Look at this.
3:16 Yeah, pretty perfect. This is perfect, but I'm not sure if it's worth it. And these are results that people show me that I was sure will never be possible.
3:25 So look at this hertz over here. Very tiny. But look how stable it is. Occasionally like blink for a moment.
3:33 Like bro, how how it's even possible. And I thought for a moment maybe he's got a vync. Maybe it's
3:41 his maximum refresh rate because that's how supposed to be on a fixed refresh rate. And I asked him, "Can you do 100
3:49 fps as well to see how it behaves?" And say, "Yeah, sure. No problem. Look, bro, I've never seen anything like that." And
3:58 another guy shared this video. Perfect 60fps. Perfect 60 Hz. Yeah, it's lower.
4:05 It's only 60, but bro, it's not easy to have perfect 60 Hz. Just look at that.
4:11 Let me play that for a moment. And it's not fixed refresh rate. There will there will be a moment with one FPS. Oh, look
4:18 one FPS. So, it's not fixed. It's still variable just just beautiful
4:25 just perfection. The good news is if you are lucky, you can only apply front edge sync and everything just works. You put
4:34 100 FPS or 120 or 60 or whatever your target is and your monitor will hold perfect 60 Hz and everything will just
4:43 feel so good and so smooth. And the bad news is it's not always that easy. Very often it's not that easy. And let me
4:51 show you how it even works. Let me start Cyberpunk again and I will use special K because it's got very unique feature to
4:59 show refresh rate from the software side. By the way, don't use this app for online games. This is thirdparty app.
5:07 You can have problem with anti-che. This is for single player games only, but it's amazing application for that. And at this point, I will give you a
5:15 friendly reminder to not be a cino like me and don't run MSI or rivet tuner statistics server alongside special K.
Chapter 4: Understanding LFC (Low Framerate Compensation)
5:24 Don't combine those apps. Only cinos like me do it. Okay, so we're back in the game. I barely do 106 fps at 4K. And
5:33 let's go to the settings. Okay, so we are in a menu, game menus, and I've got crazy 700 FPS. Yeah, it's nice to see
5:41 that, but it's just a menu. It's not a game. But my screen can only display 120 of those frames. Pretty obvious. That's
5:49 how it works. And let's make sure everything works correctly.
5:54 And let's do 100 FPS and see what's going to happen.
6:00 100 htz 100 htz Now let's check what's going to happen with 60 fps
6:09 and can you guess what's going to happen 60 hz pretty obvious okay now as you
6:16 remember my range is from 48 htz to 120 htz so what do you think going to happen
6:23 if I put 30 fps 30 fps 30 hz outside of VRR range. Is it or is it?
6:33 What do you think going to happen?
6:35 Obviously, I will get 90 Hz. 90 Hz because this is low frame rate compensation. And as far
6:43 as I know, you cannot switch it off. You cannot disable low frame rate
6:50 compensation. And this is very important. This is extremely important for VRR optimization. And let's double check what's going to happen at 10 FPS.
7:02 10 FPS.
7:05 I've got about 80 Hz. A little bit broken 80 Hz. And now another very important question. What's going to
7:13 happen at 50 Hz? On most monitors, it will happen the same. Different monitors
7:20 may behave differently. But what do you think happen at 50 FPS? Is it going to
7:28 be 50 Hz? That's inside the range, isn't it? So, let's find out.
7:35 100 Hz, huh? Interesting. Why? I'm inside the range already and I still got low frame rate compensation.
Chapter 5: What Causes VRR Flicker & How to Fix It
7:47 What about let's say 53? Interesting.
7:54 Let's go higher. Let's go 55. Huh?
8:00 What about 60? Oh, let's go back to 60 Hz.
8:08 Why? Why is that? Let's go back to 55 again. And it's not 110 htz.
8:17 Is it random? Well, it's kind of random.
8:20 There's some algorithm behind that. And you cannot switch it off and it can cause horrible things to your VRR.
8:31 Absolutely atrocious things. You cannot switch it off.
8:36 It's a little bit random. Not really random, but look how close we are to 60 Hz.
8:44 And ladies and gentlemen, the higher your refresh rate, the more crazy it is.
8:49 If you have like 480 Hz monitor, you can have that that behavior at much higher
8:58 FPS and very random. It can absolutely destroy your FPS. You've got, as I said before, you can have perfect FPS and
9:07 because of low frame rate compensation, it can randomly jump like you've got 60
9:14 Hz and randomly jump to 120 Hz or 180 Hz like multiply change the ratio between
9:22 FPS like this. We are inside the range and I've got this one. And if I've got
9:30 unstable FPS, just a little bit unstable FPS at 60 FPS, very common when you play on a controller, it's absolutely fine.
9:39 It's nice. On a mouse and keyboard, obviously you you want 120. That that that's what feels nice on a mouse and
9:46 keyboard. But on a controller, 60 is is fine. And we are very close to that. And it doesn't matter actually even 120 even
9:54 even more. Even if you have very high premium monitor, this problem is even more likely.
10:02 Ironically, ironically, the top tier monitors like super high-end OLEDs, 480 Hz OLEDs have this behavior even more pronounced.
Chapter 6: The Ultimate VRR Optimization Settings
10:15 So, how do we deal with that? First, you need to find out if you even have this problem. In general, I'm very lucky with
10:22 my VRR because three of my screens have very good VRRs and I've never had any
10:29 major problems. But finally, finally, I managed to break it. I managed to Yeah.
10:36 to break my VRR. So, this was done on Linux, but it doesn't matter. In this case, it's supposed to behave the same.
10:44 And I've managed to break it. I've got perfect 60fps, perfect frame time graph, and as you can see, this is my VRR data.
10:52 It's already wrong. It's already 98 FPS.
10:56 So, pretty different from 60. And let's take a look how this little number behaves. This is Witcher 3. Okay.
11:07 Buff. Who? What's that? What's that?
11:14 What?
11:18 Brav, what the hell was that?
11:24 Luckily, I managed to fix it and I know how to fix it. And let's take a look.
11:28 So, perfect 100 fps in Witcher 3 4K, but with upscaling. And yeah, that's pretty
11:35 much perfection. This this is this is really beautiful.
11:40 I know some people managed to have it better, but I'm super happy with that. Okay, so what's the solution?
11:46 Unfortunately, there is no one solution because every PC is different, every GPU is different, every monitor is
11:53 different. There's so many combination that can go wrong and cause that problem. But in many cases, it's fixable
12:02 or at least you can manage to do something. The only thing we cannot do it is to easily disable low frame rate compensation which is very unfortunate.
12:11 I hope it will change. I hope will at some point get that option because I personally hate it. I hate it. And for
12:21 example, PlayStation 5 doesn't have that. For some reason, Sony disabled low
12:29 frame rate compensation. If you want to play at 40 fps, you must have 120 Hz.
Chapter 7: When You Should Turn VRR OFF Completely
12:38 Only at 120 Hz, it will allow you to have 40 fps. There's no other way.
12:45 PlayStation 5 will not let you use 40 fps at 60 Hz monitor. And some people
12:52 may wonder why why they've done it, but I agree with them. I agree with them. I really dislike what low frame rate
13:00 compensation does. I like the idea in general that what's supposed to help, but I really dislike how buggy and messy
13:08 and problematic it is. And most of the time it does more bad than good. It does mostly bad and very little good. So, how
13:17 do we deal with that? First, check different limiters and especially this one front edge sync from Rivetuner
13:24 Statistics Server. And the easiest way to use this app, if you use from MSI, it behaves a little bit differently. It's
13:31 much easier to configure this app. If it's part of MSI, it applies some settings. It's very advanced if you want
13:39 to use it on its own. It looks the same here, but to have all the graphs, this nice looking graphs is quite complicated. So, you can try some of the
13:47 best limiters and see if it helps. It may help. If you're lucky, that's the only thing what you need. But if it
13:55 doesn't help, then try different limiters. One of the best limiters on the market are from Special K. Special
14:01 K's got three amazing limiters and you can try three of them. Another excellent limiter is Frame Pacer. This one here,
14:10 unfortunately, it doesn't work with any form of antiche. Even games that are mostly single player will reject this
14:19 app. Don't use those apps with any antiche. Don't even try. Another limiters you can try is from your GPU
14:26 app. For example, AMD has two very good limiters. One is Radon chill. This one here, you just apply both of those
14:34 numbers to the same value. And another limiter, a little bit hidden, is frame rate target control. And I say it's
14:43 hidden because it's only available in global settings. It's not per game. It's only in global settings. And this one's
14:51 got only one value. It's extremely strong, but also very heavy. It's almost as heavy as VSync. So, not everybody's
15:00 cup of tea. But this is the strongest limiter I know. This one here. And if you've tried everything, all the best limiters like front edge sync, special
15:09 K, and nothing works. Low frame rate compensation still screw you over. You still got VRR flicker. you cannot play
15:18 at 60 fps because your refresh rate is all over the place. Then we can try to go a little bit further and limit the
15:26 risk of low frame rate compensation to screw you over. And what we can do if you for example play at 60 fps and want
15:35 perfect 60 Hz, then you can limit to for example 100 htz or
15:42 75 htz. then you make that low frame rate compensation way way less likely to double your refresh rate randomly. So
15:51 you can change to that and if that doesn't work even then your VRR is still
15:58 unstable then unfortunately for a lot of people the better option is to disable
16:06 VRR. It's very unfortunate. It's very sad, but on some monitors, the best way
16:13 is to disable VRR. But if your monitor is very high refresh rate, because that's the higher risk, like for
16:19 example, 300 Hz or higher at such a high refresh rate, switching VRR off is not
16:27 really that painful. So guys, if you want to join the conversation about optimization, perfect frame pacing, frame time graph and now VRR
16:36 optimization, uh please join us on our Discord channel. Probably the best Discord channel in the world regarding
16:44 this topic and people smarter than me with better results than me can share their knowledge, their stuff, their tools, their optimizations.
16:55 Absolutely fascinating. Thank you for watching. Join us on our Discord channel. I will leave the link under the
17:03 video in the first comment below. Yeah, just come and you can just say hello.
17:10 That's already very cool. And guys, thank you for watching and see you in the next
