# Should You Limit Your FPS? Real Latency Testing

- URL: https://www.youtube.com/watch?v=yyvq7Oc6uhQ
- Channel: Hardware Accent
- Date: 20260927
- Duration: 19 min
- Captions: pasted by the user from YouTube's transcript panel on 2026-11-27, after the download script hit HTTP 429 (`--lang en`). The panel text is YouTube's automatic captions; timestamps were shortened from the panel format ("0:055 seconds") to "0:05" and the text is unchanged. `transcript.srt` is built from the panel timestamps: each cue ends where the next starts, so cue ends are approximate.

---

Chapter 1: Introduction to frame limiters
0:00 Hey guys, welcome to my channel. A lot of people ask me if I can test different limiters in competitive games, competitive shooters like Counter Strike
0:07 2 in front of us. I normally don't play those games, but here we are. It's Counter Strike 2. And I've checked online how professionals play this game.
0:15 And apparently the professional settings are 4x3. It stretches the screen, makes the target a little bit bigger, wider,
0:24 easier to shoot, and very low resolution below 1080p. And what we've got in front of us is Rivet tuner statistics server
0:32 from MSI Afterburner. So it's preconfigured pretty much. And on the right hand side, these green numbers is
0:41 Nvidia frame view. It's a very simple app. It looks simple, but it's based on Intel present mode, which is actually
0:48 very advanced app. And what we need from this app is PCL, which is PC latency.
0:54 It's not full latency, but give us some idea. And we've got remember this number above four and a half more or less four and a half but slightly more on average.
1:06 And let me apply one of the heaviest limiters which is rivet tuner statistic server and front edge sync which is not
1:14 the default one. It's optional one. So I will show you the settings. So what I've did, I've changed this one, this one
1:23 front edge sync from the default async and I disabled that. Okay. And because I
1:30 was getting slightly above 700 FPS, let's me do 700. So slightly below. And let me reset the numbers.
1:38 And as you can see, the latency dropped.
1:41 Now it's very often below four. It's slightly above, but less than it used to be. But as you can see, the 1% low is
1:49 actually higher and 01% also higher, more stable. So the idea is you use the limiter and it improves frame pacing. So
1:58 even though you have the same FPS, it's supposed to be smoother. However, it's such an absurdly high FPS, it shouldn't
2:06 matter. The more important is this one here. Why it's improved and how different limiters affect latency
2:13 differently. And some of you may ask, bro, why your FPS is so low? That's the challenge I'm facing. If I record
2:22 everything, all the desktop, every app that is on top of the game, I need to use this setting. And unfortunately, this settings add very heavy heat to
2:31 performance. So when I change to that and I record only the game and I will disable that and I will go back to the game. So if I'm recording like that, I'm
2:39 getting better performance, more stable, better 1% lows. Unfortunately, I cannot show you any other overlays.
2:47 It is what it is. So, I need to get that very big hit to performance to even show you what I'm doing. So, I'm applying
2:54 that and I'm disabling that. And the performance is much lower. The recommended way to test latency in this
Chapter 2: Methodology and testing setup
3:01 game is to use very specific map to test latency. And let me disable that. So,
3:08 I've got the map. It's in workshops map and CS2 latency test. As you can see, this test is nothing but an empty map
3:17 for LDAT usage. And that device you put on a screen and measures the real
3:25 latency because the PCL from Nvidia Frame View app that you see on the screen now. It's not full latency. it
3:33 completely ignores your screen and your screen is usually the biggest bottleneck in terms of latency. Okay, so that's the
3:42 map and as you can see the map is extremely light. I've got very low usage on CPU and GPU but the game is limited
3:50 to only 1,000 FPS. So I cannot go above that. I think you can do you can remove the limit but I don't know how. And as
3:59 you can see, this room is extremely simple with only one white window. This window is is very important because it's
4:06 a testing. The laser like laser sensor on the device measure how quickly you
4:13 can move the mouse and how quickly how is the delay. And on this map, we're getting 900 FPS. And let me lock to 950.
4:23 Yeah, let me lock to 950 and see if it lowers the latency or not in this case.
4:29 Again, we're using one of the heaviest limiter, front edge sync. And in this case,
4:36 it really doesn't matter much. It really doesn't matter much. Okay, let me put lower like 800. Let's see 800. So now
4:46 I'm recording very heavy recording. So very heavy hit to performance. And if you wonder how I even apply Rivet tuner
4:54 on Counter Strike, I went there properties and I've done that. By the way, I don't recommend doing that any
5:02 thirdparty software on competitive games. It's very risky. Okay guys, and let's talk about results. PC latency, as I mentioned before, it's software only.
Chapter 3: Latency results analysis
5:14 It ignores your monitor. It doesn't care if your monitor is 30 Hz, 60 Hz potato monitor, or 500, 700, 1,000 Hz. It will
5:23 completely ignore this data. It only cares about FPS itself. And what's happening inside your PC, PC latency,
5:33 and at very high FPS, it's like with real money. If you really rich, you've got a lot of money and you've got a lot
5:41 of FPS doesn't matter what you do. Any decision, any investment, any limiter pretty much doesn't matter. All limiters
5:49 barely do anything and they feel like a good decision. On the other hand, if you have very little FPS, every limiter
5:58 makes a massive difference. It adds a lot of latency, but also can improve smoothness. When you have 900 FPS,
6:08 there's nothing to improve. You brute force with 900 FPS. Of course, it's going to feel smooth. Doesn't matter how
6:15 bad the frame pacing will be. But here you go. This is 900 FPS and on my TV
6:23 only 144 hertz. I limited to 138 138
6:30 FPS. An in-game limiter is actually the best. Obviously, it's very common
6:37 knowledge. Only 6 millisecond. Every other limiter adds quite a lot. But again, it's very low FPS. And I didn't
6:44 mention that before, but my TV has dual mode. It's 4K and 144 hertz, but at
6:50 1080p, it supports 240 Hz, but without VRR. And actually, this one was very
6:58 interesting. I will mention that in a moment as well. But I could test VSYNC again internal only. It gave me 14 and a
7:06 half milliseconds. And now let me add the results from the tool from the latency testing tool. So the black bar
7:14 is showing real latency at least according to the device click to photon latency on that screen when you measure the total latency including your screen.
7:24 And as you can see this is less than 2 milliseconds theoretical just the PC latency. and click to photon 12 almost
7:33 12 milliseconds so huge difference and that's the best case scenario because I had to do each settings few times
7:40 because the results varies a little bit sometimes you get a little bit better sometimes a little bit worse so that was the best case scenario but it was going
7:48 even to 15 milliseconds real latency so very big difference and because your
7:55 monitor adds a lot of latency on top well depends what monitor But even if you've got amazing monitor, it still
8:03 adds quite a lot of latency. It kind of waters down the difference between different limiters, at least in total
8:12 latency. So that's the real numbers according to the device. Click to photon in-game limiter remains to be the
Chapter 4: Monitor refresh rate impact
8:20 quickest, the lightest, the most responsive at 17.12. But again, it's very low FPS because I'm using a TV. I'm
8:28 not a competitive gamer. If you are a competitive gamer, then you play probably closer to 500 Hz or at least
8:35 240 Hz, I guess. And that would be lower, but also the difference would be smaller as well. And as you can see,
8:44 it's nowhere as dramatic as when you compare PC latency only. And Vync at 240
8:51 Hz, as you can see, yeah, obviously it's better than VC 144 Hz. But ladies and gentlemen, what I discovered when using
8:59 the latency testing tool, it blew my mind. It's better here because it's more FPS. It's 240 FPS comparing to this one.
9:09 But when I limit to the same FPS, like 120 or 138,
9:17 240 Hz on that specific Chinese TV was slower than 144 Hz. like how come this
9:26 is impossible? This this is literally impossible. But it's a Chinese TV. I've done some research and apparently the
9:35 screen itself is too slow to properly support 240 Hz. The response time of
9:42 every pixel. The pixels don't change fast enough to support 240 Hz. And maybe something else add to latency as well.
9:51 at 240 Hz except of Vync, it's slower than 144 Hz. And I wonder if there are
10:00 more monitors when at max settings it's actually slower than the lower settings.
10:07 It's still I can't believe it's even happened. I would never believe that if I wouldn't see with my own eyes, but
10:15 it's a Chinese TV. Everything is possible, I guess. And the results for single player game Cyberpunk, there are few interesting results. As I mentioned
Chapter 5: Single-player game benchmarks
10:23 before, 144 hertz were measuring click to photon latency was giving me better results
10:31 than at 140 Hz. And again, I wonder if there are more cheap Chinese monitors
10:38 that are slower at max refresh rate than like one step lower. I wonder. This took
10:46 me by surprise. And another big surprise for me was that in-game limiter at 120 fps measure with click to photon tool is
10:54 about the same as for example async or back end sync the same pretty much the
11:01 ame front end sync slightly higher just three milliseconds longer but basically irrelevant it's single player game it
11:09 really doesn't matter AMD chill from drivers level about identical frame rate
11:15 target control higher but it's very unique in this game and I will show you in a moment because all those limiters
11:24 also affect VRR data and I've tested frame pacer now I know frame pacers got a new version I've tested previous
11:32 version I think it was called 0.5 so it's still early access and that version of the app was giving me exactly the
11:41 same latency as front end sync pretty much identical ical. By the way, don't even try to use those apps with online games because it's a third party app.
11:51 Now, Special K, I'm a little bit surprised. I think it can be my error with measurement, but I've done like
11:58 three times each test. And the average I've got was 25 milliseconds, but usually when I'm testing the VRR, the
12:07 default limiter is usually the same async for me. So I'm surprised I was getting more and I normally getting more
12:16 like bigger difference between normal and latent comparing to VRR. So this two
12:23 I usually get the same result as front end sync anyway pretty much is the same pretty much the same results again
12:31 margin of error over here. So guys, this test was done obviously on my PC and the results can be very different on
12:39 different PCs, on different games at different FPS level. As you can see at the beginning of the video, when I use
12:47 one of the heaviest limiter, front end sync, I lowered the latency, but in this
12:54 case it adds a lot of latency. And you wonder why is that? Well, the reason is
13:00 when you at 100% GPU utilization, you get penalty in latency. When you lower
13:09 FPS and make your GPU give your GPU a room to breathe, it can lower the latency even when you using one of the
13:18 heaviest limiters. So, the results can be very different for you and for everybody else. But that's results are
13:25 for me when I lower the FPS quite substantially lower than my PC could
13:32 handle. But if I was closer to 100% it would be closer together or even reverted. Another aspect I didn't
Chapter 6: VRR stability and analysis
13:41 mention before is how different limiters can affect VRR stability, but also some monitors have more stable VR and some
13:50 other monitors have that VR very unstable. And I will show you an example of probably a world record of most
13:58 unstable VRR I've ever seen. Guys, look at this.
14:05 Look at this number.
14:08 Between 60 Hz and 300 Hz, bro.
14:18 And now let me show you in game limiter in Counter Strike. Yeah, in-game limiter in Counter Strike. And I limit at 120
14:26 Hz, not 138 like it's normally advised for VRR, but much lower to give more
14:34 gap, more briefing room before max refresh rate. Let's take a look. So, this is VRR data from my TV. As you can
14:42 see, very good data because I've got fractions. So, very precise and very quick. And this is only 120 fps. Look
14:50 how unstable it is. And occasionally hitting maximum refresh rate over 140.
14:57 Insane. And for comparison, this is front end sync. Look, front end.
15:05 Less than one FPS. It's a fraction of FPS instability.
15:10 Massive difference. Very few people talk about the fact that different limiters can greatly greatly affect your VRR stability. And every game is different.
15:21 Like in Counter Strike, front end sync gives the most stability. But in Cyberpunk, the most stable for me
15:30 personally is AMD frame rate target control. So this is frame rate target control in Cyberpunk. Again, only one
15:40 FPS difference, less than one.
15:46 On the other hand, in-game limiter is not that bad in this game. It's very, very good, but not as good as you can
15:53 see. So, there are different levels of stability.
15:57 Stable, it's not bad. It's really good actually. It's it's quite good, but not amazing. And some of you may ask, and what about Linux? Well, there is good
Chapter 7: Linux and frame time metrics
16:06 and bad news. The bad news, you've got extremely limited options. Basically, at the moment, is only Mango and that's how
16:15 you apply. You just put Mango Hut in lunch options and then you use app like Mango Juice or Go Verle and you change
16:24 the limiter from late to early. And in this case, yeah, I've got perfect numbers and it's very good. It's very
16:31 good, very stable VRR, but I cannot test latency. I don't have tools to test latency on Linux, unfortunately. I like
16:39 how it feels, but that's the only thing I can tell you. And I also got this graph relationship between FPS and frame
16:47 time. And as you can see, this is 30 FPS. Massive difference between 60 fps.
16:52 But then you've got diminishing return very quickly. So look, 120 fps and 240
17:00 fps, you've got half, but it's only 4 milliseconds difference. And then you
17:06 need to pay a lot of money to be able to take advantage of let's say 500 htz monitor. And the difference is becoming
17:15 less and less dramatic. But the difference between 60 Hz and 120 or 144
17:22 hertz is huge. It's massive, enormous, gigantic. So my personal favorite limiter is front edge sync which is part
Chapter 8: Final recommendations
17:31 of rivet tuner statistics server which is also part of MSI. You can use it on its own but I think it's easier with MSI app and that's the setting I'm using.
17:42 Obviously you put different frame rate limit and a lot of people were asking me how I reset numbers in Rivet tuner and
17:50 you need to set up a hotkey for this one in benchmark app begin recording.
17:55 I set it up. It's not the default. I don't know what is the default, but it's the same for me on Linux and Windows.
18:01 So, I set to shift plus F4, but you set your own. And that's how you reset the numbers. And on Linux is very easy. My
18:10 favorite is early limiter, but I play only single player games. I have no idea how much latency it adds. And guys, if
18:19 you have any questions, I highly recommend our Discord channel.
18:22 Absolutely amazing place. plenty of people much smarter than me that can help you find the sweet spot for you, for your game, for your PC. The best
18:31 solution that fits your need for latency or whatever your priority is. If it's smoothness, then smoothness. If it's
18:38 VRR, then VR. If it's latency, then latency. But if you are competitive gamer, it seems to me that the best
18:45 solution is in-game limiter because it gives the lowest latency and you get so much FPS anyway. you brute force. So, the smoothness really doesn't matter.
18:56 With 500, 600, 900 FPS, it's smooth enough already. And hey guys, thank you
19:02 for watching and see you in the next
