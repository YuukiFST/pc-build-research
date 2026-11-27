# FPS Limiter Lag Analysis For G-Sync & V-Sync

- URL: https://www.youtube.com/watch?v=rs0PYCpBJjc
- Channel: Battle(non)sense
- Date: 20170120
- Duration: 6 min
- Captions: en

---

Hi, my name is Chris, and this is Battle(non)Sense. A few weeks ago, I got a review monitor from ASUS which I used to create an in-depth video about G-Sync.

Based on the feedback I got, it seems like this video helped a few of you guys to get a better understanding of how this technology works, and how to get  the most out of your G-Sync monitor.

The thing that many people were not aware of is that you must make sure that the game's framerate stays below the maximum display refresh rate in order to benefit from G-Sync at all times Which is sadly easier said then done as many games do not provide the option to set a specific framerate limit.

And if you use Nvidia Inspector to limit your framerate then this causes as much delay as V-Sync does.

So, as a result of these findings, I got requests for additional tests.

But, sadly, I was not able to deliver these as the review monitor was already on its way back to ASUS when the video went live. So I constantly had these questions in the back of my head, As these were indeed good questions that I also wanted an answer for.

So, even though my wife was not quite happy about it, I used a part of my Christmas bonus to buy the exact same monitor.

Which means that we will answer a few of those questions in today's video.

The first one is: Does the 'Force Off' option inside the Nvidia Inspector eliminate or reduce the delay?

The second is: Does the FPS limiter inside the RivaTuner Statistics Server, which is also bundled with the MSI Afterburner application, cause less delay then the Nvidia Inspector?

And the third question is: When you use V-Sync,  does limiting your framerate to one frame below the maximum display refresh rate really eliminate the extra delay caused by V-Sync?

So, to find out, we need to measure the button-to-pixel lag; or in other words, the responsiveness of the game.

For that, I use a high-speed camera, a gaming monitor, And a mouse which has an LED connected directly to its left mouse button which will light up when I press it.

Inside the game, I map the 'Move Left' action to the left mouse button, so that my character will move to the left when I press it For every test case, I repeat this 20 times and then I take the recorded high-speed footage, where I look for the moment where the LED lights up. And then I count the frames until I see the image change on the monitor.

This then allows me to calculate the delay between pressing the left mouse button, and the monitor showing me the result of that input.

So, when we do not use V-Sync nor G-Sync, and use the in-game FPS limiters in Overwatch and CS:GO to limit the framerate to 142 FPS at a fixed display refresh rate of 144 Hz, Then we get an average button-to-pixel delay of 35.4 ms in Overwatch; and 36.11 ms in CS:GO.

When we then enable G-Sync  and repeat the same test again, then the delays stay pretty much the same. Which is expected, as G-Sync does not add any extra delay which I already showed you in a G-Sync video, to which you can find a link in the description down below.

Now, when we use the FPS limiter from the Nvidia Inspector, instead of the in-game FPS limiter, Then this increases the delay by nearly 20 ms in both games.

Which means that we have  about the same delay as if we were using V-Sync.

So, this is bad news for games that do  not have such built-in FPS limiters; because for these, you must use an external tool to limit your framerate to stay inside the G-Sync window.

Now, let's answer the first question I got. Does the 'Force Off' setting inside the Nvidia Inspector help?

Well, the average delay did decrease, but just by ~2 ms which means that there's not much of a difference.

and the delay is still nearly as bad as with V-Sync.

Now how about the RivaTuner Statistics Server, which is also bundled with the MSI Afterburner tool?

When we use that to limit the framerate to 142 FPS, then we still get more delay than with the in-game FPS limiters, but it's less than what we get with the Nvidia Inspector.

So, when you need to limit the framerate in a game that does not have a built-in FPS limiter, then you should probably consider to use the RivaTuner instead of the Nvidia Inspector.

So if you have a G-Sync or Free-Sync compatible monitor, then you should always limit your framerate to at least two frames below the maximum display refresh rate to ensure that you benefit from these technologies.

But what if you don't have such a monitor, and the only way you can get rid of tearing is by using V-Sync, which does have quite a bit of extra delay, especially at 60 Hz?

Some people claim that by simply limiting your framerate to 1 or 2 frames less than the active display refresh rate, You can eliminate the extra delay caused by double-buffer V-Sync.

So to find out, I disabled G-Sync, enabled V-Sync, set a fixed display refresh rate refresh rate of 144 Hz, And then used the in-game FPS limiters in Overwatch and CS:GO to limit the framerate to 143 FPS.

This did, in fact, decrease that the delay that you get with V-Sync, even though it does not get as low as when you have V-Sync disabled.

So, with this method, you get less delay  when using V-Sync, while tearing is still avoided.

But, sadly, there is a drawback in the form of a periodic stutter, caused by the game's framerate being lower than the display refresh rate.

How noticeable this effect is  depends on your display refresh rate, your PC's ability to maintain this exact framerate, and the pace of the game.

So if you want to try to try this out,  then this is what you have to keep in mind.

Now, even though this video is a bit shorter than the other button-to-pixel lag analysis videos, it still took about 25 hours to do all the testing, the graphics, the script, and the editing.

So if you like this kind of niche content where I take a look at the inner workings of video games, and show you how these affect your experience, then you can help me to cover the cost of this channel by supporting me through Patreon. The link to my Patreon page, as well as a few other links related to this video, are in the description down below.

And if you want to know what I'm currently working on, then you can follow me on Twitter or Facebook; The links are also in the description of this video.

If you enjoyed this video, then please give it a like, subscribe for more, and I hope to see you next time.

Until then, have a nice day and take care. My name is Chris, and this was Battle(non)sense.
