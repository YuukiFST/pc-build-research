# NVIDIA Reflex Latency Analyzer - First Look

- URL: https://www.youtube.com/watch?v=OxEMham8GKY
- Channel: Battle(non)sense
- Date: 20201013
- Duration: 9 min
- Captions: YouTube's automatic or uploaded captions, read from YouTube's transcript panel with agent-browser (scripts/yt_panel_transcript.py) on 2026-11-27. Timestamps are the panel's; `transcript.srt` cues end where the next starts, so cue ends are approximate.

---

0:11 Gamers spend a lot of time optimizing their system to get an edge in a competitive game or to simply make a game run better.
0:19 Most of that optimization focuses on frame rates and frame times which are easy to measure.
0:24 But when it comes to measuring system latency or how responsive a game feels then this used to be a very complicated expensive and time-consuming process.
0:35 You had to connect an LED to the switch of the left mouse button You had to buy an expensive high-speed camera with which you recorded your button to pixel delay tests.
0:43 And then you had to manually go through the recorded high-speed footage count the frames between where the LED turned on and the result of that input showing up on the monitor
0:53 to eventually get the end-to-end delay of your system.
0:58 With LDAT NVidia created a tool which makes this process significantly faster and so, also allows much larger sample sizes - while the results are at least as accurate as what you get with the high-speed camera method.
1:11 However, while LDAT surely makes my life a lot easier using it still requires a lot of experience and time.
1:19 It is not designed to be used by gamers to measure system latency.
1:22 For that audience, NVidia created the Reflex Latency Analyser, which you can find in the upcoming 360Hz displays from Acer
1:31 Alienware ASUS and MSI.
1:35 Now before I tell you more about the Reflex Latency Analyser let me make clear that the Asus 360Hz monitor I have here is a pre-production sample
1:45 The NVidia Geforce Experience build I used is currently in beta And the mice from Razer and ASUS which support the Reflex Latency Analyzer use pre-production
1:55 firmware. So, this video is based on my experience using pre-production hardware and software. Also, this video was not sponsored, and I was not required to do this video to get access to that hardware.
2:08 Now, let us take a look at the Reflex Latency Analyser.
2:12 The setup process is very simple. First you use the included USB cable to connect the monitor to your PC
2:19 And then you connect your mouse to the pass-through USB port where the Reflex Latency Analyser is listening for the mouse click.
2:27 Next open the on-screen display menu Select G-Sync processor NVIDIA Reflex Latency Analyser and enable PC and Display Latency
2:37 I also like to enable the Show Monitoring Rectangle option Because then you see the area where the Latency Analyser is looking for a muzzle flash or any other sudden change in brightness to occur.
2:48 In the top left the monitor now shows the current refresh rate as well as the last measured PC and Display Latency.
2:54 This is not the system latency though as it does not include the latency of the mouse.
2:59 In this case the default size and location of the monitoring area is way too big, which leads to false results.
3:06 But this is very easy to fix as you can see here.
3:19 To get all the latency data you press ALT and R to bring up the performance overlay.
3:24 In here you see the frame rate The time between the present call entering the queue and the GPU executing that present call
3:31 The time between the frame getting in line to be rendered and the GPU completely rendering that frame.
3:37 The position of the monitoring area on your display The latency of your mouse as reported by your Reflex Latency Analyser compatible mouse
3:45 The time between the point where the operating system received the mouse click to the result showing up on the monitor
3:51 The whole end-to-end delay from pressing the left mouse button to the result showing up on the monitor And then we have the average values for the default sample size of 20.
4:01 So after you found a good spot on the map to run your tests And positioned the monitoring area properly You then just have to fire a gun more than
4:09 20 times to get an average system latency result which even holds up when compared to LDAT, which I have previously confirmed to just be as accurate as my high-speed camera testing method.
4:20 So, with a monitor and a mouse which both support the Reflex Latency Analyser it is very easy to find out which settings have a positive
4:28 or negative impact on the end-to-end latency of your system and so how responsive a game feels.
4:35 So when you connect a mouse which is supported by the Reflex Latency Analyser then you get the mouse latency in the overlay.
4:42 A mouse like the G203 on the other hand is not able to tell the Reflex Latency Analyser about its internal mouse latency.
4:50 However, Nvidia has tested the latency of this mouse and the result of this test is stored in a database from which the Reflex Latency Analyser then takes an average to measure the System Latency.
5:03 Should you connect a mouse which does not support this feature and has not been tested by NVidia either, then you will get an unsupported message in
5:10 the overlay. You will still get a PC and Display Latency result but since the mouse latency is unknown you will not get a System Latency value.
5:19 So NVIDIA’s Reflex Low Latency analyser is like LDAT, but built right into the display and nicely integrated into the GeForce Experience overlay which makes it very user friendly.
5:29 Due to customs causing delays again I sadly did not have as much hands on time with this hardware as others had before the review embargo ended.
5:38 But despite that and the pre-production state of the hardware and software, the Reflex Latency Analyser left a good first impression.
5:45 It is very user friendly, the measured system latency was accurate and there were no glaring issues.
5:52 The only real problem I came across was that even when I used one of the supported mice, which should report their internal latency to the Reflex Latency Analyser,
6:00 The mouse and system latency did not change when I lowered the polling rate from 1000Hz to 125Hz, which in my testing with LDAT, did have an impact on system latency.
6:12 I have reported that issue to NVidia and I was told that this is not the intended behaviour.
6:17 By design the Reflex Latency Analyser should get the correct mouse latency from the mouse, which is affected by the polling rate.
6:25 So again my first impression is based on pre-production hardware and software, where you have to expect that some things do not quite work as intended.
6:33 But I will make sure to test this again with the final version.
6:37 I also shared some improvement suggestions with NVidia I would like to be able to increase the sample size to more than 20, and see the number of samples taken in the performance overlay.
6:48 Once I can increase the sample size I would then also like the overlay to show the standard deviation which helps players to find out how spread out the results are.
6:57 To allow gamers to keep track of their optimization progress it would be great to have the performance overlay show up in a screenshot. And a logging feature to store all values in a textfile would be a great addition too.
7:10 Should we get logging and a larger sample size then we also have to be able to quickly clear the recorded samples to restart a test run.
7:18 Currently you must disable and reenable the Reflex Latency Analyser to do that.
7:23 Some options to change the opacity of the overlay and the text size are also needed As currently it can be very hard to read depending on what is behind the overlay.
7:32 And lastly there are 2 USB ports on the monitor, but only one of them is setup to be used for the Reflex Latency Analyser. That port needs a label so that the user knowns which port to connect the mouse to.
7:44 Again, my video is based on pre-production hardware and software so some of these points might have already been implemented are being worked on for the final version or have been planned for future update.
7:56 I will do a full review as soon as the final version is available. So let me know if there is something that you would like me to look into specifically for that review.
8:05 And that’s all for today. I want to thank my fine patrons for their awesome support and if you would like to join them then you can find a link to my patreon page in the description.
8:14 If you enjoyed this video then please give it a like subscribe for more ring the bell to get notified when I upload my next video and I hope to see you next time!
8:21 Until then, have a nice day and take care, my name is Chris and this was Battle(non)sense
