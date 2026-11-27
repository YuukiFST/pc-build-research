# Are We Testing PC Gaming Performance Wrong?

- URL: https://www.youtube.com/watch?v=LhjloQ-ORnE
- Channel: Hardware Accent
- Date: 20261110
- Duration: 16 min
- Captions: pasted by the user from YouTube's transcript panel on 2026-11-27, after the download script hit HTTP 429 (`--lang en`). The panel text is YouTube's automatic captions; timestamps were shortened from the panel format ("0:055 seconds") to "0:05" and the text is unchanged. `transcript.srt` is built from the panel timestamps: each cue ends where the next starts, so cue ends are approximate.

---

Chapter 1: Are we testing PC gaming performance wrong?
0:00 Hey guys, welcome to my channel. Today is a very happy video for me because it seems that more and more people starting to realize that maybe potentially we
0:08 were testing games very wrong. And a word of warning at this moment, this video will be extremely nerdy. We're
0:17 going to talk about FPS, but in an extremely nerdy way, and we will go down the rabbit hole, but I will talk about
0:25 Grand F Auto 4. And this game I've got thanks to Karpuzikov, absolute legend.
0:32 He just gave me this game for testing, for benchmarking. And this game is fascinating because it show us, it will show us how misleading, how extremely
0:42 misleading information from MSI after burner or rea statistics server can be
0:48 if we don't get the full data and we really need interresentment to get more data and maybe even that is not full
0:57 story. So I will get to that point but I need to show you some context to understand what we even talking about.
1:04 Let's talk about 1% low. What does it mean 1% low? And some may say okay 1% of the time you have less FPS.
1:14 Not necessary. Not necessary. It means that 1% of the frames are just slower.
1:21 What you mean slower? Are are you slow?
1:23 Are you slow? No. What I mean that some FPS are just slower and also it's easy
1:30 to forget that we get also get 1% highs. What highs are you high? So I've
1:38 got this from a friend. This is from Counter Strike to 360 FPS limiter. And
Chapter 2: CS2 benchmark results and FPS limiters
1:45 in all those cases is exactly the same performance. It's 360 fps locked.
1:52 However, as you can see, 1% low is different. And if you wouldn't see this orange graph, just the yellow graph, you
1:59 would see that, okay, this is worse because 1% is worse, but also you have
2:06 higher highs. So, you've got worse frame pacing, but performance is identical.
2:12 It's just some frames are slower and some frames are faster. And you say, "Okay, hold on, hold on. What you mean
2:20 by slower?" and faster frames. It's literally less frames and more frames. I said, "No, I'm talking about a pipeline." A pipe. You did you smoke?
2:32 And I warn you, we're going nerdy because we are going to open an Excel file. Yes, we're talking about FPS and
2:39 we're going to open an Excel file. So this is from Intel present and either cap frame X and Nvidia frame view
2:47 generate exactly the same files because all of them are based on Intel present mode. This is 30 fps limit very low FPS
Chapter 3: A closer look at the benchmark data
2:55 33 milliseconds per frame. So the application measure each frame how long each frame is and as you can see they
3:04 are not identical. They are very similar but not identical. And what those application do they measure the average
3:11 time of those frames they take some of them they make average of them and said okay on average you've got 33
3:19 milliseconds this is exactly 30 frames per second but it's not exactly frames it's just average frame time and that's
3:27 how it's calculated and different application can take bigger sample smaller sample different no bunch they
3:35 calculate a little bit differently so every application can give you different numbers but when you look closer this
3:43 application also measure FPS at different stage as I said in the pipeline and I'm not talking about smoking between simulation start this is
3:51 at the very beginning on the CPU side when the frame is even prepared and you've got different numbers then when
3:58 it's passed to GPU it's similar but not identical and then again it's different
4:05 when it's display change when the frame is passed to the screen is the very end moment, very last moment of presenting
4:14 you the frame. And many people suggest that this one actually the last one is the most representative of the feel, how
4:22 the game actually feels. If this is stable, it feels stable. If this is unstable, it feels unstable. And Revat
4:29 Tuner Statistics Server and MSI After Burner, pretty much the same thing. They show us this or this. You can choose.
4:36 You can choose in settings which one you can see but it doesn't give you option for this and Intel present mode show you
4:45 as this and this and they can show both at the same time which is fascinating and it can show you how different it can
4:54 be. Okay, so that was the most nerdy part and now let's start the game and we will start from using the most popular benchmarking tool. We're using rivet
Chapter 4: GTA IV test with MSI Afterburner and RTSS
5:03 tuner statistics server but through MSI after burner. It's a little bit different when you use them separately
5:10 and I will be using this settings but I will lock FPS to 60 fps. YouTube shows only 60 fps and doesn't support VRR. I
5:19 will be using VRR but YouTube itself it's fixed 60fps. Okay. So we are in the
5:26 game Grand Theft Auto 4 and as I said I lock to 60 fps with front edge sync.
5:32 what gives us very satisfying numbers with completely flat frame time graph and that's what we see in most
5:39 benchmarks like this numbers this data this frame time graph it's pretty perfect but I can already tell you it's
5:46 not perfect let's show you the difference between using a controller and using a mouse no application will show you the difference first I will
5:54 show you the controller and the digital foundry way of testing frame pacing you slowly rotate the camera. It's a tiny
6:03 slutter over there, but it's only 01% low. And this is how smooth it is. It's
6:11 okay, but it's not smooth. I can tell you. And because I've got VRR on my screen, it's actually smoother on my
6:18 side and less smooth on a video recording. And I know that because I already tested recording that. So, this
6:26 is the smoothness with a controller. And this is smoothness with a mouse. I don't know what this game does, but I cannot
6:33 make it smooth with a mouse. This like algorithm with the mouse that I cannot make it smooth. Impossible for me. It's
6:42 unplayable. And it's not about FPS. Like FPS alone doesn't doesn't even show you. This is
6:49 algorithm of making the mouse movement really bad. Horrendous. But this is this
6:56 is different story guys. Let me show you the data from Intel present mode because we missing FPS display. And look at
7:05 that. And look at that. Look at the frame time presence in the middle. The raw perfect green completely flat. Not
Chapter 5: PresentMon reveals what the FPS counter misses
7:13 as smooth because it's slightly different data, but very very similar to what I get in MSI After Burner or
7:21 Rivetuner Statistic Server. Almost identical. Pretty perfect. But look at the orange. Look at the orange monster
7:29 in the middle. Horrendous, guys. This is disaster. This is really bad. And by
7:37 default, MSI After Banner doesn't give you this option to show you. Revat Tuner Statistic Server. When you edit, you can
7:43 add this info to Revat Tuner Statistics Server. It's not easy, but I will leave a config file to show you how to do it.
7:52 But look at this. But guys, this is mind-blowing. I've never seen this
7:58 before in my life. Let me hide rivet tuner statistic server. Norm I've never had this problem before. But let me show you.
8:09 Look at the orange graph, bro. How it's even possible. It was perfect for a
8:16 moment, then it's bad again. But it was perfect for a moment. Now it's it's much
8:23 better, but it's not perfect. It can be perfect. I know that I had this perfect
8:30 before, but it's wrong. But anyway, the most important part is that we didn't have this information. And this spikes,
8:39 you can feel it and you can see if you have VRR, you can see that in the numbers. And when you've got those
8:46 spikes, you also got VRR flicker. But when you've got that, you pretty much if you have OLED or if you have VA panel,
8:55 it's very likely that that graph itself will cause VRR flicker and also the VR
9:03 data that I will show you in a moment as well. It also is way less stable. But look at the numbers. Rivet tuner
9:11 statistic survey is perfect. It's perfect, but completely completely missing this point because it's not
9:19 smooth. Like with a control, it's kind of smooth. It's way smoother with than with mouse and keyboard, but it it's not as smooth. It feels like
9:28 I don't know like 40 fps maybe. And it's not stable. Now, when I switch it off
9:35 and make this graph smoother, it way better. I don't know if you can feel it on the video. video is a bit
9:42 different but it's way better but still not perfect as you can see just better but not perfect but perfection should be
9:51 frame time present and frame time display should be flat and as I mentioned before you can add this data
9:58 to revatuner statistic server when you close MSI after burner and open revuner statistic server by itself you can go to
Chapter 6: Back on the desktop with the overlays
10:06 setup plugins overlay and you can load put in overlays in the rivet tuner
10:15 folder. You have some examples like for example sample one just to show you. So you have few different configs and you
10:23 can edit you can copy this data that data and make your own and if you mix and match I've made my own hardware
10:30 accent again I will share that file and you can have FPS present and FPS display
10:37 from Intel present within rea tuner statistic server as well. And now let's go back to hardware unbox video I
Chapter 7: FSR 4 frame generation and displayed frame times
10:45 mentioned before. Somebody shared this with me on our discord which I highly recommend. Uh everybody welcome. And what is interesting normally hardware
10:53 unboxed is using cap frame X but cap frame X cannot show frame time present
11:00 and frame time display time both at the same time. It can display both but not at the same time. Only Intel present
11:08 moon or rivet tuner if you add that data. But basically you need Intel present to have display time and they
11:17 were using that to show frame pacing in FSR frame generation. And this video I almost missed because even the the title
11:26 FSR they meant FSR frame generation and how it's improved. I personally don't use frame generation often because I had
11:34 a lot of problem with that a lot of problem with frame pacing. So yes, it pretty much double FPS, but I personally
11:42 didn't find it smooth. And by the way, look at the data here because they they are using digital foundry technique,
11:49 very slow camera panning using controller because that's the only way you cannot with mouse. It's very uneven.
11:57 You I challenge you try to move your mouse smoothly and make smooth camera panning. You need way way few times more
12:06 FPS to make smooth mouse movement. Even when they're talking about frame pacing and that's good. Look at this monster
12:15 over here. What the hell is that? Like brother, what the hell is that? What kind of smoothness is that? What? What?
12:22 What's that? And look at the frame time refresh rate over here. What is that?
12:30 How is it smooth? This is a disaster.
12:33 This is like 80 Hz like 40 Hz down 40 Hz up pretty much. Look how unstable it is.
12:42 Now I prepared free video as well. Let me show you the worst case scenario from Grand Theft Auto. I've recorded with my
Chapter 8: Checking VRR with the TV’s refresh rate readout
12:49 phone. So first this is 100fps limiter and this is 120 Hz screen which is
12:56 important. And look how unstable it is because FPS display, if you remember my orange monster graph, you know, like
13:03 very stuttery. Even though one graph was perfect, the other graph was monster like shark teeth. Look at this. Look how
13:12 unstable it is. And when I pause in some moments, I think it's reaching maximum refresh rate like 119. Oh, look at this.
13:22 Look at this. 119. 119 is max refresh rate. pretty much switches VRR off. At this point, the VRR doesn't work
13:30 properly. You know, a lot of people said, "Oh, just lower your FPS 3, 4 FPS, whatever, 7 FPS below max refresh rate,
13:39 and you should be fine." This is 20 FPS lower than max refresh rate, and the VRR
13:46 is pretty much broken. Even it's not just unstable, but it's pretty much broken at this point. Okay, now let me
13:53 show you the better example. when I lock at 60 fps and it's working fine mo mostly but not 100% fine but look at
14:01 this look at this this is super stable this is perfect this is when the FPS display was fine
14:09 but as you remember it was randomly broken as well and you see it switched off for a moment or was jumped to 80 so
14:18 it's smooth most of the time but it breaks occasionally And this data for me personally this
14:26 data is the most accurate how stable the FPS is alongside with Intel present FPS
14:36 display. I will share all those config files for MSI after burner for Rivetuner
14:43 statistics server and for Intel present on our discord channel. I will leave the link under the video. But yes, ladies
14:51 and gentlemen, it seems it seems and I'm pretty much convinced at the moment that we were testing games very very wrong.
15:02 But as I said, I'm happy because it seems that more and more people started to talking about that and I think this
15:09 app alone without information from Intel present is not enough. I think it's not enough. We are at this point when we
15:18 already learn that we need interpresent data as well. Ideally alongside all three graphs if possible and at the end
Chapter 9: Final thoughts on how we benchmark games
15:26 I wanted to give a big shout out to a friend of mine who promoted my channel when I was very small like 1,000 subscribers and he promoted me. So I
15:35 give a shout out to everything Tom and thank you so much for promoting me. And what this guy does, ladies and
15:42 gentlemen, he does pretty much for configurating OLED screen what I do to FPS and frame pacing. He's obsessed
15:50 about OLEDs and configuration optimization of the visuals, especially OLEDs. So guys, thank you for watching
15:58 and see you in th
