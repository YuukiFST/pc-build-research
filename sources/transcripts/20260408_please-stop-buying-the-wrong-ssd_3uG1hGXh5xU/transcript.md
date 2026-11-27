# Please Stop Buying the Wrong SSD

- URL: https://www.youtube.com/watch?v=3uG1hGXh5xU
- Channel: Linus Tech Tips
- Date: 20260408
- Duration: 9 min
- Captions: YouTube's automatic or uploaded captions, read from YouTube's transcript panel with agent-browser (scripts/yt_panel_transcript.py) on 2026-11-27. Timestamps are the panel's; `transcript.srt` cues end where the next starts, so cue ends are approximate.

---

Capítulo 1: Intro
0:00 As far as exciting PC components go, storage is pretty close to the bottom.
0:05 So, I can understand why many gamers simply add up their Steam backlog, key their target capacity into the filter menu, sort by price, and click buy. I
0:14 mean, it's not like your SSD impacts gaming performance anyway. Or does it?
0:19 Actually, it can. And even for day-to-day use, the difference between a bottom of the barrel SSD and a good one can be a lot more than you would think from quickly glancing at a spec sheet.
0:30 And I'm not just talking about performance. Some of the most popular SSDs on the market are missing an important feature that also impacts
0:39 reliability. I'm talking about cold hard cash, baby. That little DRAM cache chip
0:47 right there [music] can make a big difference. And many SSD makers just don't want to talk about it to the point
0:54 where until you peel up the sticker, it can be hard to know whether their product has one or doesn't. Why? Of
1:01 course, the answer is the other kind of cash. So, let's talk about how to tell the difference, how much it matters or
1:09 doesn't matter, and which manufacturers are transparent about their products, and which ones seem to be going out of their way to make this information
1:17 harder to find. Just like I'm going out of my way to tell you about our sponsor, Seahoo. Their new Seahoo Doro C300 Pro
1:25 V2 is a full body adaptive ergonomic chair with some features you may not be used to seeing or see whoing. See who
1:32 what I did. Learn more by using our link in the video description.
1:41 [music]
Capítulo 2: What's the difference?
1:45 What's the difference between this SSD and this one? Well, if you knew that this one came later, and if you were
1:53 already familiar with this one, you would probably think that the SE was short for second edition or special
2:00 edition, and that wow, that's a pretty good deal, right? Wrong. See, unlike the original, the sequel omits a DRAM chip,
2:09 making it about as good of a follow-up on the original as the return of Jafar.
2:14 But if you look at the product pages or the technical specifications, you will find no mention of that important
2:20 [music]
2:20 difference. Now, the SE does have things about it that are better. It moves to PCIe Gen 4, but the thing is that even
2:28 in a best case scenario, this drive hardly takes advantage of that increased bandwidth. So what is supposed to be a
2:36 product information sheet turns instead into a product marketing sheet. And WD
2:40 [music]
2:41 is far from the only one engaging in this behavior. So why does it matter?
Capítulo 3: Why does it matter?
2:46 Well, your SSD is actually a tiny little computer inside your computer with its own little energyefficient SOC called a
2:54 controller. The SOC [music] contains a CPU, firmware, its own memory, by the way, and everything it needs both to
3:01 interface with your PC and with the NAND flash chips that actually store your data. The ones that have a DRAM cache are using that to store the flash
3:10 translation layer, which is sort of like a map or a lookup table that tells your operating system exactly where all of
3:18 the data is stored on the physical NAND that makes up your storage. Aside from improving performance by just knowing where your data lives, especially as the
3:26 drive becomes more full, that map helps your SSD to organize and decide which blocks are best to erase and where to
3:34 write new data in order to minimize where. But since some drives don't have a DRAM cache, obviously that's not the only solution. Modern drives do have
3:43 some good enough workarounds so they don't need to use expensive DRAM which uh is especially relevant today for NVME drives the ones that look like this.
3:53 Host memory buffer is a feature that uses a little bit of your system memory to store this map. It's not as fast as
3:59 having it directly onboard the SSD or as large, but given that this strategy is usually employed in lowerc cost drives,
4:07 the PCIe interface has enough bandwidth for it to offer decent performance.
4:12 Finally, the map can just be stored on the good old regular NAND. None of these strategies are as good as a dedicated DRAM chip on board, though, which is
Capítulo 4: It wasn't always this way
4:20 exactly why years ago, the industry identified DRAM caches as an important factor for potential buyers and plopped
4:28 it front and center. [music] But then fast forward to today, and do you know whether your WD Black SSD has a DRAM
4:35 chip? I do. Let me explain. The top-end SN850X does, but the SN7100 and SN770 do not, which is weird because if you go
4:43 back a little further to the SN750, that drive does have a DRAM chip. Not the SN750 SE, though. [music] And things are even worse in WD Blue. Did you know that
4:51 if you buy a SATA WDL SA510 in 2 TB, it has a DRAM chip, but the smaller sizes of the same model don't? Are you
4:58 confused yet? You should be. No, really, you should be. As far as we can tell, WD
5:05 Black, blue, green, etc. are just colors that exist [music] more to trick you into thinking something is better than it is. Then they're about clear and
5:14 consistent product labeling for consumers. And WD is not the only one guilty of this. SanDisk, Seagate, MSI,
5:22 Corsair, Crucial, and NetApp have all been guilty at times of not sharing whether their drives use DRAM or not.
Capítulo 5: HMB isn't useless
5:30 Now, to be fair to our corporate overlords, please don't punish me. Being DRAMless doesn't make an SSD useless.
5:36 Doesn't even make it bad. Modern drives with host memory buffer can be perfectly performant, especially as a secondary
5:43 storage drive or for gaming. And I will always say that real world performance trumps whatever you can put on a spec sheet. But I also always say that
5:52 consumers have a right to be informed about what they're buying. And too often we were not able to confirm whether a device had a DRAM chip or didn't without
6:01 resorting to a third party resource like tech powerup or just having the physical drive in our hands so that we could peel
6:09 off the heat spreader/ sticker likely voiding our warranty. And this is important because there is one situation
Capítulo 6: Your OS storage should use DRAM
6:15 where I would strongly recommend a DRAM cache and that's as an operating system drive. This is especially true as your
6:23 drive starts to get older and more full, but you will notice a difference in system responsiveness during background operations like system updates or virus
6:32 scans. And furthermore, if you wanted to play a game that benefits from direct storage, that is streaming game assets directly from your SSD, it might not be
6:41 a terrible idea to have a DRAM cache drive for that as well. I think the most frustrating thing about this for me though is how easy it would be for
Capítulo 7: What can we do about it?
6:48 manufacturers to fix it. Samsung for all of their participation in this problem of some drives being DRMless and others not. At least actually says whether
6:56 their drives have DRAM right on the product pages. I shouldn't have to praise them for that, but here we are.
7:02 So, what do we do? Well, we vote with our wallets. WD is dead as an SSD brand now, but SanDisk still exists as a
7:09 separate entity and has had a similarly spotty history. Though, to their credit, they've begun specifying the cache in their new Optimus lines data sheet.
7:16 [music] So, that's progress. As for the companies who do disclose things properly, well, Samsung we already mentioned, but also Kingston and Acer
7:24 Predator all list whether their drives have a DRAM chip. So, as new Gen 5 SSDs continue to come onto the market, pick
7:31 the ones that let consumers know what the heck is inside them. And I mean, just generally make your voice heard. If you were researching an SSD and you had
7:40 to dig deep to figure out whether it had DAM or not, let the manufacturer know that that made your shopping experience frustrating. While you're at it, let
7:48 them know about our sponsor, Seahoo. Their new Doro C300 Pro V2 office chair was built with your comfort
7:55 in mind. Their signature Dinoore system offers full body dynamic support, not just for your back, but in the headrest,
8:02 lumbar, and armrests as well. The chair moves with you as you adjust and get more comfortable with something they call synchro flex, which means you won't
8:10 be constantly readjusting how you fit in the chair. This extends to the lumbar support as well, which allows for the chair to cover the majority of your back
8:19 without it jutting into you with some uncomfortable pressure. Their 8D bionic armrests pivot in, you guessed it, eight different directions. That's up, down,
8:27 all around. So, no matter how you're sitting, your arms can rest easy, and the fabric is made with a breathable mesh to cut down on the sweat buildup.
8:34 If you're gaming on an ultrawide monitor, you may even appreciate their ultra wide headrest as you pivot from side to side. Click our link down below
8:42 to order your CEO Doro C300 Pro V2 today. Or you can even sign up to their mailing list to save an additional $50.
8:50 If you guys enjoyed this video, maybe you'll enjoy the time we water cooled an SSD. Totally unnecessary, but definitely
