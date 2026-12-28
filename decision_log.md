# Decision log

| No. | Decision | Status | Owner | Date |
|---|---|---|---|---|
| D1 | Member rate paid per quintal = amount before advance / quantity in quintals. No advance deduction. | Approved | Ravi Vamsi | 28 Dec 2026 |
| D2 | Saraku and Gorabalu are compared only in months with at least 10 days of APMC prices; otherwise "no market data". | Approved | Ravi Vamsi | 28 Dec 2026 |
| D3 | An advance with no supply is set aside as "advance only". | Approved | Ravi Vamsi | 28 Dec 2026 |
| D4 | Chali is treated as Rashi, including 28 loaded Rashi Idi rows remarked "chali" (changed after the client's latest reply). | Confirmed by client | Ravi Vamsi; change by Shubhangi Bhattacharjee | 28 Dec 2026 |
| D5 | Rashi Idi rows without a "chali" remark are kept separate from Rashi. | Awaiting client | Shubhangi Bhattacharjee | 28 Dec 2026 |
| D6 | "Current" is read as New crop and "Previous year" as Old crop. | Assumption | Shubhangi Bhattacharjee | 28 Dec 2026 |
| D7 | Purchases with no member number are loaded as UNKNOWN (1,017 rows). | Assumption | Shubhangi Bhattacharjee | 28 Dec 2026 |
| D8 | Where amount differs from quantity x rate by over 0.1%, the recorded amount is used and the row is flagged (137 rows, listed below). | Assumption | Shubhangi Bhattacharjee | 28 Dec 2026 |
| D9 | "Sarak" is read as Saraku and "Gorbalu" as Gorabalu. | Assumption | Shubhangi Bhattacharjee | 28 Dec 2026 |

### D8 rows

| File | Transaction | Qtl | Recorded rate per qtl | Amount / qtl |
|---|---|---|---|---|
| TVAG_areca_2025_12.csv | TV10135 | 3.0 | 48670.0 | 43800.33 |
| TVAG_areca_2025_12.csv | TV10202 | 3.0 | 41326.0 | 413256.67 |
| TVAG_areca_2025_12.csv | TV10180 | 2.0 | 48230.0 | 482290.0 |
| TVAG_areca_2025_12.csv | TV10184 | 5.0 | 44640.0 | 40172.4 |
| TVAG_areca_2025_12.csv | TV10256 | 2.002 | 46360.0 | 46309.69 |
| TVAG_areca_2025_12.csv | TV10364 | 30.0 | 43700.0 | 39330.47 |
| TVAG_areca_2025_12.csv | TV10140 | 3.003 | 43650.0 | 43601.4 |
| TVAG_areca_2025_12.csv | TV10038 | 1.001 | 48250.0 | 48196.8 |
| TVAG_areca_2025_12.csv | TV10023 | 8.0015 | 47589.0 | 4757.98 |
| TVAG_areca_2025_12.csv | TV10361 | 75.0 | 43783.0 | 39404.48 |
| TVAG_areca_2025_12.csv | TV10147 | 15.0 | 50918.0 | 509176.67 |
| TVAG_areca_2025_12.csv | TV10211 | 3.003 | 47250.0 | 47198.8 |
| TVAG_areca_2025_12.csv | TV10243 | 1.0 | 48540.0 | 43683.0 |
| TVAG_areca_2026_01.csv | TV10412 | 15.0 | 48840.0 | 43954.47 |
| TVAG_areca_2026_01.csv | TV10510 | 8.0 | 44730.0 | 4472.88 |
| TVAG_areca_2026_01.csv | TV10677 | 2.002 | 52010.0 | 51953.55 |
| TVAG_areca_2026_01.csv | TV10731 | 15.0 | 49290.0 | 4929.27 |
| TVAG_areca_2026_01.csv | TV10753 | 1.001 | 46390.0 | 46340.66 |
| TVAG_areca_2026_01.csv | TV10580 | 2.002 | 42900.0 | 42855.14 |
| TVAG_areca_2026_01.csv | TV10432 | 3.003 | 48750.0 | 48697.64 |
| TVAG_areca_2026_01.csv | TV10628 | 5.0 | 48260.0 | 482634.0 |
| TVAG_areca_2026_01.csv | TV10544 | 5.0 | 49760.0 | 44788.4 |
| TVAG_areca_2026_01.csv | TV10702 | 1.001 | 48760.0 | 48707.29 |
| TVAG_areca_2026_01.csv | TV10701 | 3.003 | 51100.0 | 51043.96 |
| TVAG_areca_2026_01.csv | TV10395 | 1.001 | 47780.0 | 47727.27 |
| TVAG_areca_2026_01.csv | TV10549 | 1.001 | 46430.0 | 46379.62 |
| TVAG_areca_2026_01.csv | TV10443 | 15.0 | 41510.0 | 4150.8 |
| TVAG_areca_2026_01.csv | TV10771 | 3.0 | 45420.0 | 49964.33 |
| TVAG_areca_2026_01.csv | TV10646 | 1.0 | 42480.0 | 424820.0 |
| TVAG_areca_2026_01.csv | TV10500 | 8.0 | 42550.0 | 425520.0 |
| TVAG_areca_2026_01.csv | TV10459 | 2.0 | 48930.0 | 489350.0 |
| TVAG_areca_2026_01.csv | TV10554 | 5.0 | 48291.0 | 4829.2 |
| TVAG_areca_2026_01.csv | TV10695 | 2.002 | 50760.0 | 50705.29 |
| TVAG_areca_2026_01.csv | TV10651 | 10.0 | 44110.0 | 4411.2 |
| TVAG_areca_2026_01.csv | TV10654 | 3.0 | 46100.0 | 50713.67 |
| TVAG_areca_2026_02.csv | TV10958 | 8.0 | 47283.0 | 4728.25 |
| TVAG_areca_2026_02.csv | TV10973 | 15.002 | 46330.0 | 50953.27 |
| TVAG_areca_2026_02.csv | TV11051 | 15.0 | 52530.0 | 525320.67 |
| TVAG_areca_2026_02.csv | TV10930 | 1.001 | 45040.0 | 44991.01 |
| TVAG_areca_2026_02.csv | TV11076 | 1.001 | 48380.0 | 4833.17 |
| TVAG_areca_2026_02.csv | TV11034 | 8.0 | 53490.0 | 534910.0 |
| TVAG_areca_2026_02.csv | TV10966 | 2.002 | 42170.0 | 42125.37 |
| TVAG_areca_2026_02.csv | TV11090 | 1.0 | 48390.0 | 43551.0 |
| TVAG_areca_2026_02.csv | TV11173 | 3.003 | 46130.0 | 46080.59 |
| TVAG_areca_2026_02.csv | TV11008 | 10.0 | 46482.0 | 41833.6 |
| TVAG_areca_2026_02.csv | TV11271 | 150.0005 | 49713.0 | 44741.14 |
| TVAG_areca_2026_02.csv | TV11149 | 1.0 | 50150.0 | 55167.0 |
| TVAG_areca_2026_02.csv | TV10910 | 15.002 | 46754.0 | 51422.28 |
| TVAG_areca_2026_02.csv | TV11162 | 15.0 | 48000.0 | 479974.67 |
| TVAG_areca_2026_02.csv | TV10854 | 8.0 | 45594.0 | 41034.62 |
| TVAG_areca_2026_02.csv | TV11097 | 10.0 | 42720.0 | 46988.2 |
| TVAG_areca_2026_02.csv | TV11204 | 15.002 | 51180.0 | 56288.49 |
| TVAG_areca_2026_02.csv | TV11118 | 1.001 | 45130.0 | 45079.92 |
| TVAG_areca_2026_02.csv | TV11026 | 2.002 | 44380.0 | 44334.17 |
| TVAG_areca_2026_03.csv | TV11458 | 15.0 | 47350.0 | 473524.67 |
| TVAG_areca_2026_03.csv | TV11490 | 3.003 | 56640.0 | 56581.09 |
| TVAG_areca_2026_03.csv | TV11675 | 225.0 | 50470.0 | 5046.86 |
| TVAG_areca_2026_03.csv | TV11623 | 3.0 | 44440.0 | 4444.0 |
| TVAG_areca_2026_03.csv | TV11493 | 3.0 | 51580.0 | 515840.0 |
| TVAG_areca_2026_03.csv | TV11516 | 10.0 | 50776.0 | 5077.6 |
| TVAG_areca_2026_03.csv | TV11480 | 3.003 | 46950.0 | 46899.43 |
| TVAG_areca_2026_03.csv | TV11533 | 1.001 | 53820.0 | 53763.24 |
| TVAG_areca_2026_03.csv | TV11483 | 4.9985 | 45540.0 | 455546.66 |
| TVAG_areca_2026_03.csv | TV11462 | 2.0 | 46400.0 | 51040.0 |
| TVAG_areca_2026_03.csv | TV11558 | 2.0 | 51740.0 | 5174.5 |
| TVAG_areca_2026_03.csv | TV11593 | 3.003 | 47410.0 | 47359.64 |
| TVAG_areca_2026_03.csv | TV11378 | 2.002 | 45840.0 | 45792.71 |
| TVAG_areca_2026_03.csv | TV11566 | 2.002 | 54170.0 | 54113.89 |
| TVAG_areca_2026_04.csv | TV11983 | 2.002 | 48610.0 | 48556.44 |
| TVAG_areca_2026_04.csv | TV11871 | 3.003 | 54640.0 | 54581.42 |
| TVAG_areca_2026_04.csv | TV11875 | 10.0 | 54612.0 | 546121.0 |
| TVAG_areca_2026_04.csv | TV11735 | 5.0 | 53790.0 | 537920.0 |
| TVAG_areca_2026_04.csv | TV11837 | 3.003 | 50560.0 | 50506.49 |
| TVAG_areca_2026_04.csv | TV11739 | 2.0 | 52010.0 | 5201.0 |
| TVAG_areca_2026_04.csv | TV11911 | 8.0 | 54313.0 | 48881.25 |
| TVAG_areca_2026_04.csv | TV11880 | 1.001 | 54953.0 | 60387.61 |
| TVAG_areca_2026_04.csv | TV11831 | 3.003 | 49380.0 | 49327.34 |
| TVAG_areca_2026_04.csv | TV11934 | 2.0 | 51570.0 | 515740.0 |
| TVAG_areca_2026_04.csv | TV11912 | 3.0 | 47810.0 | 52591.33 |
| TVAG_areca_2026_04.csv | TV11870 | 3.003 | 49360.0 | 49306.36 |
| TVAG_areca_2026_04.csv | TV12009 | 10.0 | 51750.0 | 56926.1 |
| TVAG_areca_2026_04.csv | TV11815 | 2.002 | 52910.0 | 52854.65 |
| TVAG_areca_2026_04.csv | TV11945 | 5.0 | 52130.0 | 57345.0 |
| TVAG_areca_2026_05.csv | TV12197 | 5.0 | 55330.0 | 553254.0 |
| TVAG_areca_2026_05.csv | TV12262 | 15.002 | 58207.0 | 52379.42 |
| TVAG_areca_2026_05.csv | TV12296 | 8.0015 | 51220.0 | 512075.24 |
| TVAG_areca_2026_05.csv | TV12305 | 5.0 | 51260.0 | 5126.2 |
| TVAG_areca_2026_05.csv | TV12156 | 10.0 | 58650.0 | 64518.7 |
| TVAG_areca_2026_05.csv | TV12326 | 45.0 | 57140.0 | 62852.56 |
| TVAG_areca_2026_05.csv | TV12301 | 15.0 | 50017.0 | 500168.0 |
| TVAG_areca_2026_05.csv | TV12335 | 150.0 | 50750.0 | 45675.65 |
| TVAG_areca_2026_05.csv | TV12300 | 1.001 | 59250.0 | 53274.73 |
| TVAG_areca_2026_06.csv | TV12493 | 1.0 | 54880.0 | 60364.0 |
| TVAG_areca_2026_06.csv | TV12397 | 2.002 | 51910.0 | 51853.65 |
| TVAG_areca_2026_06.csv | TV12433 | 15.0 | 56660.0 | 566578.0 |
| TVAG_areca_2026_06.csv | TV12398 | 1.001 | 52650.0 | 52593.41 |
| TVAG_areca_2026_06.csv | TV12400 | 2.002 | 54890.0 | 54832.67 |
| TVAG_areca_2026_06.csv | TV12453 | 3.0 | 51777.0 | 46599.67 |
| TVAG_areca_2026_06.csv | TV12438 | 8.0 | 49530.0 | 4952.5 |
| TVAG_areca_2026_06.csv | TV12466 | 8.0 | 50660.0 | 5066.25 |
| TVAG_areca_2026_06.csv | TV12362 | 1.001 | 56220.0 | 56159.84 |
| TVAG_areca_2026_06.csv | TV12505 | 2.0 | 55110.0 | 5511.0 |
| TVAG_areca_2026_07.csv | TV12625 | 8.0 | 57200.0 | 62921.62 |
| TVAG_areca_2026_07.csv | TV12634 | 2.0 | 60000.0 | 6000.5 |
| TVAG_areca_2026_07.csv | TV12608 | 2.002 | 46000.0 | 45951.05 |
| TVAG_areca_2026_07.csv | TV12626 | 3.003 | 48080.0 | 48028.97 |
| TVAG_areca_2026_07.csv | TV12609 | 1.001 | 54660.0 | 54602.4 |
| TVAG_areca_2026_08.csv | TV12708 | 2.0 | 57330.0 | 51599.5 |
| TVAG_areca_2026_08.csv | TV12754 | 3.003 | 46270.0 | 46222.78 |
| TVAG_areca_2026_08.csv | TV12758 | 3.003 | 54170.0 | 54113.89 |
| TVAG_areca_2026_09.csv | TV12896 | 3.003 | 47560.0 | 47509.82 |
| TVAG_areca_2026_09.csv | TV12855 | 2.0 | 47900.0 | 4790.0 |
| TVAG_areca_2026_09.csv | TV12849 | 3.0 | 43377.0 | 433766.67 |
| TVAG_areca_2026_10.csv | TV13083 | 4.9985 | 49262.0 | 44348.7 |
| TVAG_areca_2026_10.csv | TV13013 | 3.003 | 46860.0 | 46811.52 |
| TVAG_areca_2026_10.csv | TV12986 | 5.0 | 51990.0 | 519872.0 |
| TVAG_areca_2026_10.csv | TV13078 | 3.003 | 44370.0 | 44321.01 |
| TVAG_areca_2026_10.csv | TV12982 | 10.0 | 46910.0 | 4691.1 |
| TVAG_areca_2026_10.csv | TV13064 | 15.0 | 45600.0 | 41038.2 |
| TVAG_areca_2026_10.csv | TV13155 | 1.001 | 53530.0 | 53471.53 |
| TVAG_areca_2026_10.csv | TV13109 | 1.001 | 46087.0 | 4604.4 |
| TVAG_areca_2026_10.csv | TV13023 | 5.0 | 52042.0 | 57246.6 |
| TVAG_areca_2026_11.csv | TV13442 | 5.0 | 43530.0 | 435330.0 |
| TVAG_areca_2026_11.csv | TV13415 | 1.001 | 44430.0 | 44382.62 |
| TVAG_areca_2026_11.csv | TV13371 | 2.002 | 47870.0 | 47818.18 |
| TVAG_areca_2026_11.csv | TV13346 | 3.003 | 48360.0 | 48309.36 |
| TVAG_areca_2026_11.csv | TV13400 | 3.003 | 45780.0 | 45732.93 |
| TVAG_areca_2026_11.csv | TV13362 | 3.0 | 49160.0 | 44244.67 |
| TVAG_areca_2026_11.csv | TV13418 | 10.0 | 45500.0 | 4549.6 |
| TVAG_areca_2026_11.csv | TV13296 | 1.0 | 52930.0 | 58224.0 |
| TVAG_areca_2026_11.csv | TV13464 | 150.0 | 49970.0 | 499681.53 |
| TVAG_areca_2026_11.csv | TV13315 | 3.0 | 51050.0 | 45949.33 |
| TVAG_areca_2026_11.csv | TV13367 | 8.0 | 51123.0 | 5112.25 |
| TVAG_areca_2026_11.csv | TV13498 | 45.0 | 48380.0 | 483771.33 |
| TVAG_areca_2026_11.csv | TV13433 | 2.002 | 45780.0 | 45732.27 |
| TVAG_areca_2026_11.csv | TV13412 | 10.0 | 46900.0 | 4690.3 |
| TVAG_areca_2026_11.csv | TV13360 | 2.002 | 41070.0 | 41025.97 |
