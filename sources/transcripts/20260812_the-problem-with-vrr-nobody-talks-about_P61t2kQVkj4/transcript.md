# The Problem With VRR Nobody Talks About

- URL: https://www.youtube.com/watch?v=P61t2kQVkj4
- Channel: Hardware Accent
- Date: 20260812
- Duration: 24 min
- Captions: pasted by the user from YouTube's transcript panel on 2026-11-27, after the download script hit HTTP 429 (`--lang en`). The panel text is YouTube's automatic captions; timestamps were shortened from the panel format ("0:055 seconds") to "0:05" and the text is unchanged. `transcript.srt` is built from the panel timestamps: each cue ends where the next starts, so cue ends are approximate.

---

Chapter 1: Understanding VRR flicker
0:00 Hey guys, let's talk about VR because a lot of people seems to have a big problem with that. Two in particular, VR
0:07 flicker and that for some people VR makes it less smooth than fixed refresh
0:13 rate with VR off. So I've made few videos how to get this satisfying number in Rivet tuner statistics server part of
0:21 MSI after burner. Actually, it was a series of video and a journey through rabbit hole and the viewers helped me
0:30 learn and whatever I've learned from you guys through the comments I also shared in next videos. So, a lot of people have
0:40 problem with VR and they have better experience with VRR off. Let's talk about this. Let's talk what I've
0:48 learned. So, I've got VR. This is 4K 120 Hz screen and my VRR range is
0:56 between 48 Hz and 120 Hz. Probably the most common range. And at the moment
1:03 I've got 100 FPS and yeah, almost 100 perfect 100 Hz, but not perfect. Not
1:10 exactly perfect. As you can see, that overlay from the left top corner is part of special K. I shouldn't use both of
1:19 this together. They're not stable. They shouldn't be used together. But I'm you using this for the video. So let's just
1:26 close this for a moment. Now VRR flicker as I said is quite common. A lot of people talking about this. For some
Chapter 2: Causes of refresh instability
1:34 people it's not a big problem and is very different from screen to screen.
1:39 OLED screen usually have it worse. And one of the consensus why it's happening it's when you have very high contrast
1:47 which is OLED and VI panels they have the highest contrast especially OLEDs but VI panels also suffer from that
1:56 problem from VRR freaker and apparently it happens mostly when you have big variance big swings in refresh rate.
2:05 Now, even if you have perfect FPS, your refresh rate is not perfect. And let me show you in this video. So, for
2:14 me, recording an overlay on my monitor, actually on my TV. I'm using a TV for my monitor is quite difficult because yeah, I need to use my phone to record the
2:23 screen, but somebody else done it, so I'm showing a video of that. So, he's got 64 fps behind that. And that's
2:30 overlay showing the refresh rate. Some monitors or some TV call refresh rate
2:37 FPS because for most part it's supposed to be the same, but that's not always the case. So, let me show you this one.
2:45 Yeah, look how unstable it is comparing to actual FPS. How it's jumping to over
2:53 100 so easily. How big is the swing? So, very unstable.
3:00 And that apparently one of the reason why you experience or you may experience VRR flicker, but also it seems to be why
3:10 for a lot of people VRR makes it feel less smooth than fixed refresh rate and
3:17 especially if they have very fast monitors. Like fast I mean like 300 Hz or more. And art.com makes some tests.
3:25 They compare some monitors and yeah it's different different monitors react different very different level of
3:34 flicker and I wonder is it because of different level of contrast and black level but VA panel don't have better
3:42 contrast than OLED are the best but they're second best in terms of contrast
3:49 and in this case this is the worst so maybe that's not everything it's just like maybe half of the story and also
Chapter 3: Low frame rate compensation
3:56 there's another aspect you've got a range you've got like very common range is that starts at 48 hertz and what
4:05 happens if you go below that it's not that VR will switch off in some cases yes like PlayStation 5 if you go below
4:13 48 htz then VR doesn't work but on PC in pretty much every case if you go outside
4:21 of that range below 48 htz you've got low frame rate compensation, LFC. And
4:29 what it means that you've got for example 45 FPS and that will be translated to 90 Hz. So you are still
4:38 within VRR range because FPS and refresh rate is not the same. In many case it's kind of the same but it's not the same.
4:46 They need to cooperate together to be the same. But that's not always the case. And I think this is one of the biggest most common misconception even
4:55 amongst people who really know the subject that it's not always the case how low frame rate compensation behaves.
5:04 And I've got my first h moment when somebody shared this screenshot on Steam forum. Let me show you. So, this is very
5:13 high-end monitor 4K 120 Hz. But take a look at the VRR range. Yeah, G-Sync
5:22 range. This is G-Sync premium range from 10 Hz to 120 Hz. What do you think
5:30 happens when it's got like 10 FPS or 20 FPS?
5:36 Does it work at 20 hertz? No, it doesn't. It's like, huh?
5:42 So what about different monitors? What about other monitors? Is it always the case that it doubles below and doesn't double above?
5:54 Also not the case ladies and gentlemen and for me it was moment. And also different limiters can behave very
6:03 differently but also depends of the monitor of your GPU. There's like a lot of variables VR. So this guy here shared
6:11 a lot of amazing information with me on hardware unboxed discord channel. This guy here and he shared with me this
6:20 video in particular very fascinating. So this is 100 fps with async limiter which is default on rea statistics server and
6:29 absolutely perfect 100 fps but take a look again at the refresh rate how unstable it is.
Chapter 4: Mitigation with FPS limiters
6:41 So, as you see, crazy unstable. And these two videos made me think even more. So, this is async but with frame
6:48 generation. And because he's got 120 Hz screen, so he limited to 58 fps first.
6:56 So, when he doubles, it's supposed to be 116. So, he doesn't hit the maximum and doesn't trigger VSYNC. So let's take a
7:05 look how unstable how crazy unstable it is at 58 htz just slightly below 60 Hz.
7:13 Look at that. Look. So he hit he is hitting 120 pretty much 119 but goes to
7:21 double digit and look where it ends. How low it goes. It 68.
7:29 68. That's like huge swings. And now let's check front edge sync.
7:38 Look how beautiful it is. Like absolutely beautiful. Like one herz difference. It cannot be better. But it it had some more swings for a moment.
7:50 But in general way better. Just different limiter and you've got way more stable experience. And this
7:58 supposed to it can reduce flicker. but also improve the feeling of smoothness
8:05 even though the FPS is as smooth as with async. It also makes the refresh rate more stable. So lets me switch the FPS
8:14 limiter in Rivia tuner statistics server. And if you interested that's my settings I've got frame presentation
8:22 front edge sync this one is disabled and unlimited here it means I have to manually reset the counter. If you want
8:31 to use it as an overlay and for the overlay to keep resetting yourself, so you don't have to use a hot key to keep
8:38 resetting the number, you can change it to ring. And it means that I think every five or 10 seconds it will reset the
8:45 numbers similar to steam overlay and then you just can keep playing and the 1% loss will reset instead of endlessly
8:55 buffer. So let's switch it off and let's go back to the game. Now I've got a little bit unstable,
Chapter 5: Real-world testing scenarios
9:02 but it doesn't matter. Now limits to 100 hertz within the game.
9:11 Okay, 100 hertz. Apply.
9:15 You can ignore this one. This one doesn't matter. Now we are not interested how stable or unstable it is.
9:21 Uh but let reset the numbers. On the top left corner, we've got special K overlay
9:29 which start with FPS and next to it we've got refresh rate. It's not it's not exactly the same what monitor says
9:38 but very close. It's just more stable than actually with the monitor. So 100 Hz that's how it's supposed to behave.
9:45 Now let's check 45. 45 is just outside of the range. And then it's supposed to
9:52 change to 90 Hz. So, let's try let's try that. 45.
10:00 Yeah, 45 should be 90 Hz.
10:05 And it is 90. Perfect. So, low frame rate compensation works. Now, let's lower to 30.
10:14 And that's a little bit weird.
10:16 It will be 60. It will be 60. But it's not always 60. Okay, let's try. It will be 60.
10:25 It's 60. But take a look at that. It's 90 now.
10:31 Just change itself. Most of the time I've got 90. But not always.
10:38 If I go from 45 or for from here, I usually get 60.
10:48 I usually get 60. Look at that. It's got 60.
10:52 But then change to 90. Actually, I didn't have that before. Before it was sticking to to 60 Hz. But if I were going from like 10
11:01 and it's even different ratio. If I've got 10 FPS, I've got 80 Hz or 70 here
11:08 should be 80. So eight times the ratio is eight times. Very difficult to use mouse. 20 FPS
11:16 should be 80 I think. So four times and that's three times. So it's not
11:24 always double that for sure. But we are outside of range. Now what happens if we
11:31 are inside the range 48 or 50? Let's do 50.
11:38 50 fps it's inside the range 50.
11:44 Apply 100 htz 100 htz.
11:50 What about 52? It's already becoming unstable.
12:00 Okay. But it's 104. What about 54 for example?
12:08 Look what's happening now. This is very close to 60 fps. And look how unstable
12:14 it is. How unstable. 55
12:21 110. I'm still within the range. This is just 5 fps from 60. If I'm at 60,
12:31 look 60, it's 60 Hz. But I go just 5 FPS slow just for a moment just 1%.
12:41 This is unstable. If if you remember when you see the how hertz are actually swinging, they swinging like 10 hertz.
12:52 So look just five. This is insane.
12:55 Nobody's talking about this. Very few people know about this. I didn't know until today. This is this changes a lot.
13:03 So what's the solution to that? Well, let's close close it.
Chapter 6: Practical solutions and tips
13:09 There are few solutions. One solution so one solution is you can switch VR off.
13:15 And a lot of people actually do that, but that's not necessarily the solution.
13:20 When you use very stable FPS limiter like front edge sync for example or special K. Special K also have very good
13:28 limiters. Just be very careful. All those limiters are designed mostly for single player games. For online games be super careful because they these apps
13:38 can be considered as cheating as modding. So be careful. So you can switch it off. You can use very stable
13:45 FPS limiter with VRR on. For me personally, I've tried many options and on my screen VRR is better. Like 60 fps
13:55 or above 60 fps feels perfect. For me even 30 fps like VRR for me is always better. I've tried with off. I've tried
14:04 with fixed refresh rate and for me it doesn't feel as good as with VR, but for
14:11 a lot of people it feels worse. So you can switch it off. You can use half
14:17 VSync. You can check how to do it. But normally, actually, let me show you on Nvidia, you can use Nvidia inspector and
14:27 then you can have half refresh rate, 1/3, 1/4. Yeah, it's very limited, but you can also adjust the refresh rate of
14:36 your monitor as well. So for example, you can have 240, but maybe you can do I
14:42 don't know 120 or 144 or like different and then you have half from that. So you
14:50 have some freedom but not full freedom but I think maybe enough but it's very heavy because it's fing I personally I'm
14:58 not a fan of that but for some people is the best solution and maybe it's the best solution on your PC on your monitor
15:05 as well. on mine is not. And I've tested on three monitors. I've got two big gaming TVs. So, this is 120 Hz. This is
15:15 144. And it's got actually 240 Hz mode as well. But I've also got 1080p monitor
15:23 with just 75 Hz with VR and it's amazing for 60 fps. The 60 fps on that monitor
15:31 feels fantastic. And because the wrench is so narrow, it never does this silly thing with doubling down. Never. It's so
15:40 stable. It's beautiful. Funny that sometimes the lower tier gear
15:47 works better and the higher end more expensive gear because of this complexity, it can make it worse.
15:57 Anyway, RTS Skyline. So, this is if you have VRR off. Let me show you how it works. So, you've got it here. You put,
16:06 for example, your maximum, your maximum for me is 120. And you press this this one.
16:15 And then you've got half. And it's kind of similar to half VSync, but not exactly. But some people swear for that.
16:24 Like they love it and they said it's the best solution. But again, on my monitor, it didn't work. But it did work on some
16:32 monitors. And unfortunately guys, with all these things, what is the best limiter? Tell me what is the best. The only way to know is to test because all
16:40 of this stuff works differently on different PCs. So, I'm just sharing what I know and hopefully smarter people than
16:48 me will come under the video and share better tips. Actually, that's the case with many of my videos. I made just a
16:56 simple video and way smarter people than me just share their tips and tricks and then I've learned from them and make
17:04 another video which is amazing. I love that. That's the best part of making those videos for me personally. So
17:10 that's another solution. Special K with normal limiter actually. Special K is fascinating app. Let me open this again.
Chapter 7: Advanced software tools
17:20 Okay, I've closed Rivet Tuner Statistics 7 and let's open special K. Uh you open the menu with control shift and backspace and you've got this menu here.
17:31 So that's the limiter here. And you've got different you've got three limiters
17:37 actually here. Uh normal low latency for VRR optimized and latent. So with ving
17:47 off and let's try this one. I really like this one. Just again be careful because all these apps can be considered
17:55 as modding for online games. Don't use it for online games. And you've got three different limiters. And let's use the last one. This one here.
18:06 You've got different option with all of them. But let's try this one and right click. And you've got all these
18:13 different options here. And a lot of people said it's the best. And as you can see, these options look a little bit
18:21 like half Vinc. But I don't think it's the same because the latency is way lower than with actual half VINC. But
18:30 even though like these options, some of these options are designed for VR off, I still have better results if I combine
18:38 them with free sync in my case. But this is amazing application. Absolutely fantastic. I love it. It's just
18:45 complicated a little bit, but it's very powerful. Not just for FPS uh limits.
18:51 Absolutely fantastic. Now, if you are on Linux, early limiter is the best.
18:57 There's not much options really. And just let me show you how it works. So, this is a screenshot from Linux. I've
19:05 got Resident Evil 9 over here. You press this gear option. You add mango hat command between the symbols of
19:13 percentage. Now it's a little bit annoying that you have to do it, but you do it once and don't then you can forget
19:20 it will always apply. So that's actually cool. You just do it once and Mango Juice is one of two popular apps that
19:29 controls Mango Hut and you just do early and for example 100 hertz and it gives fantastic results. Actually, this is my
19:38 personal favorite option, but this is only for Linux. Not for everybody, but that's an option. Now, another option is
19:45 to just switch VRR off, especially if you have very fast monitor. If you've got like 300 hertz or more, maybe that's
19:53 the best option because VRR itself doesn't add any latency or very very
20:00 little. But for example, you've got 300 Hz monitor and you limit to 60 FPS
20:07 because that's what your hardware can handle 60 fps, then VRR would adjust or
20:14 supposed to adjust to 60 Hz or maybe multiply and it would be 120 Hz or 18 or
20:21 maybe 300, I don't know. But it can make this very unstable. But with 60 fps, 300
20:29 Hz is just perfect multiplication, just five times. So, it's supposed to at least work best this way. And for a lot
20:38 of people, it does. The faster monitor people have, the more likely they find it VR off as a better option from what
20:47 I've heard. Um, I don't own such monitor, but that's what I've heard.
Chapter 8: Final thoughts on optimization
20:51 Another option is frame rate target control in Adrenaline. just for AMD but it's very heavy. Rad on chill is also
21:00 for AMD and it's much lighter and still excellent option. This is for people who don't like to use any third party app
21:08 and both of these limiters are excellent. They're very different. Rad on chill is over here and it's actually funny because it's got two options. It's
21:16 designed to save power, but most people use it just to limit FPS. And in this case, just to limit FPS. You have both
21:24 numbers the same. Doesn't matter which one. That's your choice. 94. Well, ideally, it's exactly half or third of
21:33 your maximum refresh rate if you are not using VR. with VR doesn't matter that much, but if you want to switch it off,
21:43 if it's 100 hertz, it must be 50 FPS or 100 FPS. And the second one, it's somewhere below. And this is a little
21:51 bit funny because this one is only for global setting. You won't see this option per game, only for global
22:00 setting. And frame rate target control is extremely heavy. It adds pretty much
22:07 exactly the same latency as VSync, triple buffered VSync when it's limiting
22:13 FPS. So, this is very heavy. I kind of okay with that on a controller, but on a
22:20 mouse and keyboard is too heavy for me, but some people love it. For a lot of people, it gives the best result. So,
22:28 that's an option. And again, I have no idea what will work best on your PC.
22:34 Every PC is different. And at the end, you can also test. I'm not saying do it.
22:39 I'm just saying test lowering your max refresh rate a little bit. Like for example, if your monitor is 144 hertz,
22:49 try 120 Hz because some monitors can be even overclocked and they behave worse
22:55 at absolute max. So lowering may help in some cases or may not. But the only way to know if it helps is to test. So that's what I wanted to share with you.
23:05 I think the most fascinating stuff is about how your monitor can double the refresh rate comparing to FPS. Like the
23:13 ratio is not always one one even even that's actually mind-blowing to me within VRR range. And that instability
23:23 especially like doubling down and going back to 1 one ratio 1:2 ratio back and forth that can
23:30 be a disaster. So for me this is fascinating and probably worth exploring. And guys if you can share
23:38 with everybody watching this video what's the best solution that worked for you maybe we can find like the best
23:45 examples that people should try. Oh, try this or try front end sync like it works for me. Or no, just switch it off
23:53 because it's rubbish. You will get no flickering, the maximum refresh rate, best response time, best latency, best
24:02 for everything. Whatever works for you, if you can share that would be fantastic and I will try to gather those info,
24:09 educate myself and make another video based on that. Hopefully summarizing everything. Guys, thank you for
24:16 watching. If you stay to the end, I love you and see you in the next one.
