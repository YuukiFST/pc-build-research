# AMD Anti-Lag+ | We Need To Talk

- URL: https://www.youtube.com/watch?v=K_k1mjDeVEo
- Channel: Battle(non)sense
- Date: 20231122
- Duration: 14 min
- Captions: en

---

With Anti-Lag+ AMD recently introduced an answer to NVIDIA’s Reflex feature.

But why should you care? Well, we all want our games to feel responsive and smooth.

And multiplayer games to have as little lag as possible.

To achieve that it is important to play at high frame rates, which is why we try to exact as many frames per second from our graphics card as possible.

Now, for every frame the GPU renders the CPU must first process the data sent by your mouse, keyboard, or controller.

And for multiplayer games it must also process the data you receive from the server.

Then it has to simulate the gameworld and prepare the data the graphics card needs to render the next frame. Besides that, the CPU also has to deal with all the other processes and applications that are running in the background. So, to get the highest frame rate possible, we need to max out our graphics card.

To achieve that our CPU must have the data for the next frame ready by the time the GPU finished rendering the current frame.

We cannot have the graphics card wait for the CPU, as that will reduce the frame rate. So, we just need to get a CPU that is enough to fully utilize our GPU and all is good, right? Well, sadly this creates a problem.

Now our CPU prepares more frames per second than the graphics card is able to render.

Which means that the graphics card is now a bottleneck for the CPU.

This render queue then creates backpressure in the game engine, which we feel as an increase in system latency, as all the processing of the input data, the server data and the simulation of the game world takes place before the graphics card renders a frame.

Simply put, a maxed out graphics card increases the delay between our input and the result showing up on the monitor.

So. We don’t want to be CPU limited, because we cannot get the highest frame rate out of our graphics card then. But we also don’t want to be GPU limited because that makes games less responsive.

So how can we fix this.

AMD and NVIDIA first tried to address this issue on the driver level with AMD Anti-Lag and NVIDIA Ultra Low Latency However, as I could show in many videos over the years, these features are frankly a waste of time.

Turns out poking the game engine from the outside only results in marginal latency savings that do not have a noticeable impact on our gaming experience.

NVIDIA eventually changed how they approach this issue, and with Reflex they provided a solution that fixes the problem right where it occurs, inside the game engine. This is why Reflex can cut the system latency in half, in many games.

Now, how about AMDs new Anti-Lag+ Well, there is much to talk about but first how did I test it. For the monitor I used the 360Hz 1440p Asus PG27AQN And while the PC is not the latest and greatest, it is still capable of maxing out the graphics cards. Now to avoid problems with the GPU drivers when switching between AMD and NVIDIA, I decided to simply do a clean install of Windows 11 23H2 on 2 separate, 1 terrabyte M.2 SSDs from Samsung.

So, I had one SSD with a clean windows install and the AMD drivers for the RX 7600 and another with a clean windows install and the NVIDIA drivers for the RTX 4060Ti.

To measure the delay that you are affected by when playing a game I have to test the entire end-to-end latency of a system.

For that I use the Display Latency Analyser Tool, and I always run its software on a separate PC, because it is easier to use and avoids that the software affects the PC I am testing on.

Besides that, this approach also puts some viewers concerns at ease, because that way the software as no idea which GPU I test, or what game I use. I do not use AMDs System Lag or other System Latency overlays because these do not tell the full story and in some cases are even misleading.

So, let’s see at some results already.

In Fortnite I measured an average system latency of 41.3ms at 126 frames per second with the RX 7600 maxed out.

Setting the in-game frame rate limiter to 120 FPS reduced the system latency significantly.

For the next test I disabled the frame rate limiter and enabled Anti-Lag+ in the AMD Adrenalin software. This resulted in about the same latency reduction as with the in-game frame rate limiter, while the frame rate was reduced by just 2 FPS.

With the RTX 4060Ti maxed out I measured an average system latency of 40.05ms at 132FPS.

With the in-game frame rate limiter set to 120, the system latency was reduced significantly. Then with the in-game frame rate limiter disabled, and NVIDIA’s Reflex set to on in the video settings of Fortnite, we also see a massive system latency reduction while we lost just 1 FPS. So, I can already see some of you hitting the comment section asking: If I just need enable the in-game frame rate limiter to cut the system latency in half, then why do we even need Anti-Lag+ or Reflex?

Well, not every game comes with a built-in frame rate limiter, and those which do might just allow you to choose from few of presets, which can reduce your framerate significantly.

But more importantly the framerate limit that you set inside the game, is static.

If your PC cannot always maintain that frame rate, then your graphics card will get maxed out occasionally, and when that happens you will experience a sudden spike in system latency.

Simply put, you can think of both Anti-Lag+ and Reflex as dynamic frame rate limiters which constantly adjust the frame rate limit to operate your graphics card on the razors edge of almost being maxed out.

This is how you can maximise the frame rate, while at the same time avoiding that system latency bump that occurs when the graphics card gets maxed out.

Which makes it the perfect solution to our problem.

Next, let’s look at Overwatch 2.

Without a frame rate limit I measured an average system latency of 50.75ms at 131 FPS with the RX 7600 max out.

With the in-game Frame Rate limiter set to 6 frames below the maximum, the system latency was cut in half.

Anti-Lag+ reduces the system latency significantly, but it gets beaten by the in-game frame rate limiter. However, as I mentioned before, using a static frame rate limit has its downsides and further optimization by AMD could improve this result.

When we then look at the results from the RTX 4060Ti, we also see a 50% reduction with the in-game frame rate limiter.

And with NVIDIA’s Reflex, we get the same latency reduction while losing just 1 FPS.

Next is Apex Legends. With the RX 7600 max out I measured 32.41ms on average at 140FPS With the frame rate limiter set to 134 by using the fps max startup parameter The system latency was reduced by 1 third.

A result that Anti-Lag+ is sadly not able to achive.

With the RTX 4060Ti, we see Reflex again perform as well as the in-game frame rate limiter, which is exactly what we want to see.

Then there is Counter Strike 2. Currently it is not possible to use Anti-Lag+ with this game, because valve blocked the driver, and so you cannot even launch the game.

More on that in a minute. The results of the RTX 4060Ti are interesting, because Reflex reduces the system latency more than the in-game framerate limiter.

I have done additional tests with other NVIDIA GPUs and on a different PC, where I have seen the exact same behaviour. So, this shows that Reflex and potentially Anti-Lag+ can outperform an in-game frame rate limiter. Now let’s compare Anti-Lag+ and Reflex When it comes to the hardware requirements you need an RX 7000 series graphics card.

So you have to buy a new graphics card if you want to use this feature and AMD did not explain why they cannot support older cards.

To me this requirement seems very strange, considering that Reflex works with any NVIDIA GPU that has been released since 2014.

But not just their hardware requirements differ greatly, the way how they integrate into the game does too.

Support for Anti-Lag+ is added by AMD, not the game developer.

AMD does that by injecting their code into the game engine and detouring dll functions.

NVIDIA on the other hand provides a software development kit that game developers can use to add support for Reflex directly to their game where NVIDIA also provides support with the integration and optimization.

Now, what are the risks of using either of these features.

The way how AMD decided to inject Anti-Lag+ into the game is basically the same as hacks or cheat software attack a game, which not just might trigger Anti-Cheat protection, it instantly did trigger Anti-Cheat and got players banned.

This is why valve blacklisted this driver and why AMD quickly released a new driver where they disabled Anti-Lag+ entirely.

And it is still disabled in the current driver at the time that I make this video.

As far as I know this patch note is the only official statement from AMD about this incident.

I could not find any other communication from AMD – like an apology for getting players banned. At the time of making this video I also don’t know if all players who got banned for enabling Anti-Lag+ got their ban lifted or not.

Reflex on the other hand is implemented by the game developer So there is no risk to have it trigger Anti-Cheat protection.

Now what are the pros of Anti-Lag+ over Reflex.

AMD can add support for any game they like, as they don’t have to involve the game developer.

AMD “just” has to spend the time and resources to find out where to inject their code into the game and then rigorously test their integration to make sure that they inject at the right place.

With Reflex we get a very clean integration into the game engine and the games options menu. Reflex is also optimized by the game developer and NVIDIA to make sure that you get the highest possible latency saving in every game that supports it.

Another huge benefit is that Reflex is supported by any NVIDIA GPU released since 2014.

And if you use Reflex together with a G-Sync monitor, then you don’t have to manually cap the frame rate below the maximum refresh rate of the monitor.

Reflex takes care of that. If you want to know more about that then you can find a link to my setup tutorial in the description. Now what downsides does Anti-Lag+ have.

Injecting Anti-Lag+ into the game does not only create the risk of getting banned, Game updates can also degrade or even break Anti-Lag+ support depending on what the game developer changed. Then there is the barrier to entry as you need the latest RDNA3 GPU to use Anti-Lag+ which makes absolutely no sense to me – and AMD did not explain why the requirement is that high. Performance wise there is inconsistency between games – but that could be improved with further optimization. The first-time activation of Anti-Lag+ inside the Adrenalin software requires a restart of the entire game for Anti-Lag+ to work.

And if you own a FreeSync monitor then you must still use a frame rate limiter as Anti-Lag+ does not keep the frame rate inside the variable refresh rate range of the monitor.

Pretty much the only downside of Reflex when compared to Anti-Lag+ is that only the game developer can add support for this feature.

However, considering the risks and problems of AMDs approach, I am not sure if that even is a downside. So here is what I do not understand. Why did it not occur to AMD that making Anti-Lag+ behave like a hack, is a problem.

And why did they not talk to the game developers before they enabled Anti-Lag+ for their multiplayer games. AMD is already working with game developers to optimize their games for their GPUs and implement their FSR upscaling technology.

So why did they decide to hack their way into the game to get Anti-Lag+ supported instead of working with the game developer? Surly it isn’t more work to help the game developer implement your latency mitigation feature properly, than trying to figure out on your own where to inject your feature into the game, test the integration, then keep fixing it when a game update breaks the integration, and also work with Anti-Cheat solution providers to not have them ban players for using Anti-Lag+.

In fact in 2021 I talked to an engineer from AMD about Anti-Lag, and how it gets beaten by a simple in-game frame rate limiter. I did suggest that for the Anti-Lag successor they should work with game developers to get that feature integrated and optimized.

But back then I already felt that there was no interest in that which I found disappointing.

So for those of you who invested in an AMD GPU I just hope that the Counter Strike 2 bans were enough to wake up AMD. They must lower the quite frankly silly hardware requirements of Anti-Lag+, provide game developers with a software development kit and work with them to integrate it properly.

As they have done and are still doing for other AMD exclusive features.

And that’s it for this video. So until next time, have a nice day and take care.

My name is Chris and this was Battle(non)sense
