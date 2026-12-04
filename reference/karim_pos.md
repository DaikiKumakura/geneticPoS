# Relate user-supplied MR and colocalization results to the Karim benchmark

Keep user-selected results and check their correspondence to the
published Figure 1a MR+coloc thresholds. The input values are user
verified. The reported rates are historical group proportions.

## Usage

``` r
karim_pos(mr, coloc, mapping = list(), metadata = list(), links = NULL,
          benchmark = c("v3", "v2"))
```

## Arguments

- mr:

  Data frame or local CSV/TSV with mr_id, target_id, indication_id,
  exposure_id, outcome_id, build, locus_id and numeric mr_p. Optional
  columns: numeric l2g_share and mesh_similarity, logical measured,
  coloc_id, and l2g_version (the Open Targets release the L2G share came
  from, e.g. "v8").

- coloc:

  Data frame or local CSV/TSV with coloc_id, exposure_id, outcome_id,
  build, locus_id and numeric h4. Supply signal_id in both inputs when
  matching individual signals.

- mapping:

  Optional named column mappings for mr and coloc.

- metadata:

  Optional list with mr and coloc elements. Each is a named list of
  file-wide constants or a data frame keyed by one-based source_row.
  Values fill missing fields; conflicting values are rejected. Supply
  qtl_type = "eqtl" for known eQTL results to mark them outside the pQTL
  reference.

- links:

  Optional data frame or CSV/TSV with mr_id, coloc_id and basis. Each
  link asserts a user-verified correspondence. Conflicting identifiers
  prevent reference assignment. The MR outcome study and indication are
  still required.

- benchmark:

  Version of the Karim et al. preprint whose Figure 1a MR+coloc contrast
  is applied: "v3" (default; corrected, 20/39 launched in the support
  group) or "v2" (20/36; reproduces geneticPoS 0.5.0).

## Details

Missing mapping values are looked up in the bundled snapshot by exact
gene symbol, MeSH indication ID and outcome ID. Measured status uses the
gene symbol. Conflicting or unrecorded values stay missing.
User-supplied values take precedence.

The L2G share threshold (0.5) was set on Open Targets Genetics v8
(October 2022). Later Open Targets Platform releases recompute L2G, so a
share from another release may pass or fail the threshold differently. A
user-supplied L2G share not recorded as v8 sets l2g_caution to TRUE and
raises a warning; the verdict itself is not changed. Values from the
bundled snapshot are v8.

## Value

A list containing candidates (one row per MR result), benchmark (the
applied contrast), references (the full bundled benchmark table), and
inputs (source tables).

## Examples

``` r
keys <- data.frame(exposure_id = "P1", outcome_id = "D1",
                   build = "GRCh38", locus_id = "L1")
mr <- cbind(keys, mr_id = "M1", target_id = "G1", indication_id = "UC",
            mr_p = 4e-10, l2g_share = 0.67, l2g_version = "v8",
            mesh_similarity = 0.91, measured = TRUE)
coloc <- cbind(keys, coloc_id = "K1", h4 = 0.93)
karim_pos(mr, coloc)
#> $candidates
#>   exposure_id outcome_id  build locus_id mr_id target_id indication_id  mr_p
#> 1          P1         D1 GRCh38       L1    M1        G1            UC 4e-10
#>   l2g_share l2g_version mesh_similarity measured source_row coloc_id
#> 1      0.67          v8            0.91     TRUE          1     <NA>
#>   l2g_share_source mesh_similarity_source measured_source l2g_caution
#> 1             user                   user            user       FALSE
#>   matched_coloc_id   h4         status missing_fields       match_basis
#> 1               K1 0.93 thresholds_met                exact_identifiers
#>   reference_group                reference_id historical_launch_rate
#> 1       supported karim2026_v3_fig1a_mr_coloc              0.5128205
#> 
#> $benchmark
#>                  reference_id      group phase1_n launched_n relative_success
#> 1 karim2026_v3_fig1a_mr_coloc  supported       39         20         4.835742
#> 2 karim2026_v3_fig1a_mr_coloc comparison     7176        761         4.835742
#>   rs_lower rs_upper
#> 1 3.535472 6.614224
#> 2 3.535472 6.614224
#>                                                                       pos_id
#> 1 karim_pos_c7e6fccb48043a3fd0b0e7ca4b70445b6a7fa8b8daeb0255098a1f00ed1fc927
#> 2 karim_pos_c7e6fccb48043a3fd0b0e7ca4b70445b6a7fa8b8daeb0255098a1f00ed1fc927
#>                                                                source
#> 1 https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.full
#> 2 https://www.medrxiv.org/content/10.64898/2026.02.23.26346731v3.full
#>   historical_launch_rate
#> 1              0.5128205
#> 2              0.1060479
#> 
#> $references
#>                                                                         pos_id
#> 1   karim_pos_0318100206342dcf1e90f79f9793ff5cdef1423e6636a3439b639047126e9a76
#> 2   karim_pos_05b3b5e4020a6a624365b1bbd3cd5c54446f28a30ee5fd63271d86f0bf794403
#> 3   karim_pos_05b86430bbdf50c39fae333310176115d223ce253b0640abf0731664c101c817
#> 4   karim_pos_070650f1c2f19c8b3c31e83d67696cacccf5c963da051025fdd924523c008b4f
#> 5   karim_pos_078cc260bbc1a311c8b6b829a7dffbabd61ae133b0ad95d062fb2f593f98eb2e
#> 6   karim_pos_09322a8b4a52ec3f7f70deb0f18728a4487fadc31e0aa8b3ef6009a47c451396
#> 7   karim_pos_095051a634ece30aa3a05f9c6172600a5852c2157907fb2944ee9208bdd05df8
#> 8   karim_pos_098d9b2663c0e5ef22b71ebb16a7811c712cba143753640525d7ca0128d5ae4f
#> 9   karim_pos_09b4a39621c2dd21e9a0e57414fc60f4e9dbf41933796e614725c9dd019ae5bd
#> 10  karim_pos_0aec2c98c26a87d7dd9fcf0df5d720da3f675b15af56fe7849d37ce89443580d
#> 11  karim_pos_0b037ed72d8835cde6a84b9d36beebca44cc29572ddaed9494293f379c608297
#> 12  karim_pos_0b3ee68c70e0765e2feb8bc88803ba93d2710f31576c433462e1c5155fb47caf
#> 13  karim_pos_0b7bff6fb7d5350fb3d6eec92e53961bd7ec80463656c8a9793c8f3aa54a9abe
#> 14  karim_pos_0c3466aa31dcd20dde064c7f2ded5123dfa3548b17542c928c5120404b9b229b
#> 15  karim_pos_0c93a984deea8603504fc4c73e601e908e8cc0386074b0f292695e2920e8a3ad
#> 16  karim_pos_0ddf3fc49290ca37658895e0d0b34927a760b1bde4efe4feb284685ff14373b4
#> 17  karim_pos_11450f7076b0168af9c47d55a0640987bf1e3b7badaf1408f99fbbd04e7b74e3
#> 18  karim_pos_13b93905565362b7ecf023c93b9a5618fda7e48798d09af7d70a58e30ca64880
#> 19  karim_pos_15ac62f31a70b8b1e5dc0302185b238f5bf99bdb31c836fdd5c9003478d2dafd
#> 20  karim_pos_16b0ecb2f50d325db11ca38e76d44a15eb9f2f0e835bb8e0b1ef9217033d8448
#> 21  karim_pos_17de75264b7bf23404bef86fad94612e5ef1064e534fbb9e4747824ca77d4372
#> 22  karim_pos_17fd7a1d79c6049b829ac729b793a27dae7ecc1c8b4fa31dae18f389cf4770af
#> 23  karim_pos_19eb9afda99f5af3f9ef67c4943baedb62f6ceed7b0d3ff852c7a7335baf628a
#> 24  karim_pos_1edabb01d0d3b4286c6de7e7c99134de77ce8aeb5141f3e03fd9790861444b61
#> 25  karim_pos_1efd747e3790aaaa9c2c108deb26478e980f1cc0e7877c0d74970f82b47a6d03
#> 26  karim_pos_20e49c24211f83df2a0ca19322a382bf0322c89a77a975e37a617de298a03fed
#> 27  karim_pos_225b43b070265072c272dc6ebdcecbb7bdfc0838dc758d8128eada21091b4ae8
#> 28  karim_pos_238f35874f4c5bd388283e0b5f5c792fb9b122f401d13b73b2ef1f1b0464cc8b
#> 29  karim_pos_250ea6d968843b010aea6248eb1cb6a7ca99b701be08dbc6b12ea4a0777a0f67
#> 30  karim_pos_2548ddc7898ee6050300dd81295e3229aa9e3598d2c75bd187f63370b3057ef4
#> 31  karim_pos_269664c917cc9f8ad0f5d41e334c22a21baae27a9246b59a94b8fca320e8ee26
#> 32  karim_pos_2b387cefd62e23510b687a42c18989eb341d608e97550af4bdc191b2dfcb657c
#> 33  karim_pos_2d2b5d151178d746c864d45ded44b4586f8a1237835b8ff67427e0397b32db3e
#> 34  karim_pos_2e10aeaf8e0ceb5eaa718b14c07bed9e8669e24d99505f90a8ce2106810ec8a4
#> 35  karim_pos_2f28e5c231ed57fa7089f30cd9b05599e0b2ef748a1beeb85502083463d6cbf9
#> 36  karim_pos_309fd937f74c8ecf107553ac3b72822be9ca2ce9ad2ec49019899bb977110d59
#> 37  karim_pos_3166011da6e12a02c2fce99169a3bc644dbaf689dfa5df8334fcb157a38dfb5f
#> 38  karim_pos_332622173d96de8440826889627bac248216feedb01bf946964926eb6890eb77
#> 39  karim_pos_37258d4abe528acfd43453ea84000548ebeeacc6718bd216c32798e9f93135f9
#> 40  karim_pos_37758a6d2a184ce770273d8342bac4eef26595d6af9ce991c6e5443ef4f1841c
#> 41  karim_pos_399b6ac588b00f0b35a0b8f9269738d949bdc6d02755b6169cf4b54dbe6116d2
#> 42  karim_pos_3c946538270ed05908444bc2b3589aa9081172d701d26998c09c807f8618568e
#> 43  karim_pos_3dbfb04ba5aab04fe9ab5a0d1d7b55fae342af750fa5a88a5cbd334d38e598ac
#> 44  karim_pos_3fac92da81a84796aedefdc119eaeb09efb4f6cdf3497c4c93a380b6d29407d9
#> 45  karim_pos_40bdb329f96288dc339ea3286558fcd32d29908def87fd47290f5937f346cf1b
#> 46  karim_pos_43a0eb44a0aab884c1e5d3da111df589d792bdeb8a16ac71013ce368a0d0a0d2
#> 47  karim_pos_4b3ace28841d72842855eacc635eba54a12a7503efa4f00e3eadacfca0db93aa
#> 48  karim_pos_4d2f491c1e200ef0511615d81e9d1691f4e7f660210e78c2170ba83b673ab336
#> 49  karim_pos_4f2184f7a7e12469a05a8a9232463534b2d005e0cfa06c2f3c0ff7e133488e89
#> 50  karim_pos_4fedccfcbb253e54a6ff60e262723eba8f4ab9ab20236f36d98be358a1d1228a
#> 51  karim_pos_50e6b1c8fd115c988d8bcff2689c6c9d24024128534dfa546490dd75bbc5928e
#> 52  karim_pos_52ab558bd3234bb73a74c84bf7512e701000fa1e13c00009f8efdcafbef1c803
#> 53  karim_pos_573ee349cd468f307a5904a89bf685f3a33886af68ef2ac22b192a5eba549848
#> 54  karim_pos_5923b234e4ca42aff17a219df1da151feb9ba5cced6b1e33c0f88b6fb3e5bd60
#> 55  karim_pos_5ad7c398148a1d2b2fcff144bf0873171f63cb7772d2cfe7fe145b1e6caae37c
#> 56  karim_pos_5b691a5e3134877630304100ba0a7a97e88532f7768a132733d829bddf6caf83
#> 57  karim_pos_5cfe94ea28eda1eaa0c10b75e4f6980dc318f4d2dc4377a9b8bc2d94aad53ec4
#> 58  karim_pos_5d036529b0e8604f55c5713c4e0209dfec7247322ba9de3dcf80afe2daae8226
#> 59  karim_pos_5d4d110456b09ab8b43431a914bbdc5a7aad969af05b7af4e9a055e5f7e19d3b
#> 60  karim_pos_5d58d2c4a78fc87ec1a0ce2f6ca6a2384c343951601e2e955e13a9c062b76cfa
#> 61  karim_pos_5f9449c8fec6b9c68b424edd9931e9e4cab96d361bf4d696c458406f8ab9ee6d
#> 62  karim_pos_6264d8dad67b1d0a641f7b0980e5846268747ea764e9bb09087a2d998dd6409e
#> 63  karim_pos_665f752c7ab93934dbc3a070de7d76edf253615b72bf04b998f8d32cfabf60de
#> 64  karim_pos_6aa3389c37dfda66660fb289a523df7260224e35b1af4eda59cab66edfd5b9c3
#> 65  karim_pos_6d18cf1cc53dfe5a1a08eeeaada9ba3915b58a1fc525d479b83f230b20cfa934
#> 66  karim_pos_6eb8d10a1ed8dd6261b6b4e798cf0dba8ab794da20c7591b3479237530202251
#> 67  karim_pos_715455c64e7427b99241c6e33107b1c54cbf3c2df08d768e2d2686e5a3e8fbe6
#> 68  karim_pos_75293bf5190aed84b59534fe6d705911ee8ee833b35261ce306a0b77438c9e8b
#> 69  karim_pos_799161879cfc95ca5ea798a930be0e742ac952c582e8fb1785b0730c636f4d21
#> 70  karim_pos_7b209d92ed977dc4557c8f15279d7c2e7128f969578a3ff308a439c20a318a1d
#> 71  karim_pos_7c193dfd397ce80fcfa1e90b824dcc534b9303cbb54ec760bc4c065ed599ceeb
#> 72  karim_pos_7d8c0431dd4373ebbb3551fb484ffde5ffa8cbbcaea093497866f4a00816ff89
#> 73  karim_pos_7dfd9c30ebfcdb99883fb089fc6c71643bde8906dc6d9546c0eed93ae69b4b6c
#> 74  karim_pos_7f6362c9f92d3aec1114403e8f1ff8eb87a718f13b9c38fb5a9c3910760c94c2
#> 75  karim_pos_821c6680389ef4533bee21e3eaf530ed74bd116010a90ae64b88b5e674f4895d
#> 76  karim_pos_8235680174adb3cb12a077629115470f40f0b48051870240bc0bc11d960be73d
#> 77  karim_pos_8782474a1c3d30ef0c4e832545b7354b61b685b6f9259d27da9a4a5797904898
#> 78  karim_pos_8800165758eda9bdc59d1d948701c429a45f712ed61c7389288e17859a5539a2
#> 79  karim_pos_897d4e37532d1d263faee015b3cf3fc25d6c94cca65370909f8714d0016e838e
#> 80  karim_pos_8a75a5c15641392f46645761bf0025005f20f0c2c1dc475cbe8aff284640476b
#> 81  karim_pos_8af98afb245641b05f6f5b795338a29062ebd8de1a5174534746e64e338a2dcb
#> 82  karim_pos_8b8c794207492382103c9356e2e4959718df300200d56e0eba86718a892b40d3
#> 83  karim_pos_8bae53cce5080d4085a05a5afc3be1fd2562df28f2facf0238b1e57f0bac4a9d
#> 84  karim_pos_8e6d2049146f44edb46ff4f042fdf444a0368dd79dc69afc99e207b2e19990f2
#> 85  karim_pos_9140ebc22e7f6387e9f91765b1eabf277dfb71f1aeaaedd1b8f33839039da5c2
#> 86  karim_pos_918ef02d54f51b8f0e982ad72b634e698c1703d640c934b4ea74f08fc7f38e8a
#> 87  karim_pos_9531cc0c1d09ace4ec1294f3a2a5856f7711a07e7694c548a18cf7f0f6da1436
#> 88  karim_pos_9542194180e6cb31f2f03c5f704996bdb468a50f3d9d1a7202d5caaa7932e012
#> 89  karim_pos_95f9e173a68d8004520e5cdb49636a8b742063c9805e0e859b6c89b985952cb4
#> 90  karim_pos_9ab6bdd733575e84aabbce435f7aeaee9eb1ab186b30c0a37af1c1f34040f31d
#> 91  karim_pos_9ef76e7cc6e56ad674471f52b48816eab27c9b3609202ef1b87531993aa27580
#> 92  karim_pos_a1f26ca52b9bf22c7650b59448ee01de73ff38e591fbb6ebf69062d7d02ab945
#> 93  karim_pos_a58d80b5ae72d5c54d6eb7d95cf83dcf63d88807b1cbad59af5a0ef3bb61fbca
#> 94  karim_pos_a5d6a3bf8f646ca7ce26009a090e1ef078d4370a9978124cccc670ba11d1b675
#> 95  karim_pos_a631f2eeb9c48ec8ace57ee4e77efc8f48e4c9c3b01ab74f1a6fb88627600fee
#> 96  karim_pos_a7080a00fbcbd0b4a6f2dcf77483d3526a1a82074536cdf575630caa2a6685dd
#> 97  karim_pos_a785ffca5a3c683d4e33b568c8c2ee27d235851f5a0a12f021e45285b0310b9e
#> 98  karim_pos_a79cf2c7ac2295542af2e639c02c49feb07e225a4e26143b70d6b239ece8d064
#> 99  karim_pos_a819643b237942f42778a2a213610f0beb7d99ba46aae21ef0538b4c5395bec7
#> 100 karim_pos_a8dfd2e9e54575a5c861604fd8c2309db6985b212d3eb17a8e8c15f1ad46aa8b
#> 101 karim_pos_aba86bf806d7065d3e5334f895cdbaf159d43b3b9a4a87e907f97a4e640716a0
#> 102 karim_pos_ad518ef7867e5145247d6eac082f8f9366738324e574bb18b7e8ca20f802e143
#> 103 karim_pos_ae05cfe806664f777cd38af42daa0cad1357acc65385b64dc6199cf5d5858e1b
#> 104 karim_pos_aeac8687a315038e52c2e609c0a886d41228ea824c263b4e97adab83f1c8dfcc
#> 105 karim_pos_b19703b3909ca9cd8862e75e9809d7421b75e350abbe1c9e37b3e2761f5e0943
#> 106 karim_pos_b45709b710d1c8a049a1a03785517611c8590250672e8e9e0ecef7035f834f94
#> 107 karim_pos_b4f1706e63df3676566d36fb73cbc489507bdf4f749225b19f14dbfb27bdc027
#> 108 karim_pos_b9175b3a338ac1ffcb88c859463241419d2c173fe0ab0d9dd1489b80bb199870
#> 109 karim_pos_ba4ef5480651a8d5e3f1e860bc8cbe6ca35e9588b13b27d3727fd1a85d09512f
#> 110 karim_pos_bf89f0f2428558fe80a6b4c8b72bf71eb000256be11c602a7904ac1cbc66f0ba
#> 111 karim_pos_c26d8391af4c0717161d4cff10bec6a5f47248b9edbc2f7f487443fea4ea4dab
#> 112 karim_pos_c7e6fccb48043a3fd0b0e7ca4b70445b6a7fa8b8daeb0255098a1f00ed1fc927
#> 113 karim_pos_c812d343d8ed191abba2cde56ff93ac968bdd7d8f007cb1b215a4747d182ab4d
#> 114 karim_pos_c9eb0cb01d46e1a0e7a3871a4287c52ef17b534ffd930a88f775bcfd9e529e86
#> 115 karim_pos_cb42b8225ef85745f37e5d1636196b9ff87b4b245a8b0493e8f54e22c76aec38
#> 116 karim_pos_cc5cd991e082e70a9b42e2ae30a5c3c7ef700a3e22279138994c625770d0fa9c
#> 117 karim_pos_ccdf2e470b5ee7ebee6cc1c7333717d85e2500e9eaf148654d2c6d8e4916822b
#> 118 karim_pos_cd18719453dd9b0cfce0ae33f43163a1ce5eaefda6cf2c6525c4f56768f55b44
#> 119 karim_pos_d40975e5c7bac0c60d21340386873a1e0acebba7d31d5fcd3243dcf4fb7f7052
#> 120 karim_pos_dc750c695664e2fe1af85c7fa0f6df1580fb6c94cbd1c15c99ba7cc14c37d0d9
#> 121 karim_pos_ded57797255364cc06f18e9c177ce58e85d18681313f645452f0c9adb96b1cc4
#> 122 karim_pos_e1a5a75359f3ab7724d93f3ba6e091de5470eae0454328d2b6d48acd8604e40c
#> 123 karim_pos_e533046762eca5c0384eff84ac5df76052e50ab557f0f5b76372fa029b2a2bf1
#> 124 karim_pos_e739d5cbbce005ceb66237989addb483685f7a545f32aba51b26bfe1280623e5
#> 125 karim_pos_e8105893388d4c28ffc5d5e44764b25bd94119e72990e9156e8c8ff1a9333a00
#> 126 karim_pos_ea0246f5438997067f045a8e8a8774195004b27057546ec48829aaf081e853a5
#> 127 karim_pos_ec0f2bde81904698ad56248caca426dfa7f77b3b88973db79caa1b1a094d82f5
#> 128 karim_pos_f05777867fd3f01c4d9267ed423c9d15a36be4d729dfe4433643f661e1b7834c
#> 129 karim_pos_f08b5bb29f9e98741e6937699cf7d2854d50ee26a8cd04e0a6c2aad959a1040d
#> 130 karim_pos_f6dc3a2fefd5969c361a79cf8dcdb72fbe96bc356f4951e1657bcca86dd7e9bd
#> 131 karim_pos_fd6c0d2d0897cde99b87144a58ff16163854121da5dac0c8660af859736b7a77
#> 132 karim_pos_ffbae5c39b1804542922af60a8acb765bc1fe9a85d868f9ac8a039a81df3acb6
#>     source_table            source_figure
#> 1           ST14                     <NA>
#> 2            ST6                Figure 1c
#> 3           ST14                     <NA>
#> 4            ST4 Figure 1a (published v3)
#> 5           <NA> Figure 1a (published v2)
#> 6            ST6                Figure 1c
#> 7           ST11                     <NA>
#> 8           ST15                     <NA>
#> 9           ST12                     <NA>
#> 10          ST11                     <NA>
#> 11           ST4                Figure 1a
#> 12          ST11                     <NA>
#> 13           ST4 Figure 1a (published v3)
#> 14          <NA> Figure 1a (published v2)
#> 15          ST15                     <NA>
#> 16           ST4                Figure 1a
#> 17           ST4                Figure 1a
#> 18          ST15                     <NA>
#> 19          <NA> Figure 1a (published v2)
#> 20           ST4 Figure 1a (published v3)
#> 21          ST15                     <NA>
#> 22           ST4 Figure 1a (published v3)
#> 23           ST4                Figure 1a
#> 24          <NA>                Figure S2
#> 25          ST12                     <NA>
#> 26           ST6                Figure 1c
#> 27           ST4                Figure 1a
#> 28          ST11                     <NA>
#> 29          <NA>                Figure S3
#> 30          <NA>                Figure S3
#> 31          ST14                     <NA>
#> 32           ST4                Figure 1a
#> 33          <NA> Figure 1a (published v2)
#> 34           ST6                Figure 1c
#> 35           ST6                Figure 1c
#> 36           ST6                Figure 1c
#> 37           ST4 Figure 1a (published v3)
#> 38          <NA>                Figure S2
#> 39          ST14                     <NA>
#> 40          ST14                     <NA>
#> 41           ST6                Figure 1c
#> 42          ST14                     <NA>
#> 43          <NA>                Figure S2
#> 44          <NA> Figure 1a (published v2)
#> 45          ST12                     <NA>
#> 46           ST4 Figure 1a (published v3)
#> 47          ST12                     <NA>
#> 48          <NA> Figure 1a (published v2)
#> 49          ST15                     <NA>
#> 50          <NA> Figure 1a (published v2)
#> 51          ST14                     <NA>
#> 52           ST6                Figure 1c
#> 53           ST6                Figure 1c
#> 54          <NA>                Figure S3
#> 55          ST14                     <NA>
#> 56          <NA> Figure 1a (published v2)
#> 57          ST15                     <NA>
#> 58          ST12                     <NA>
#> 59          <NA> Figure 1a (published v2)
#> 60          ST12                     <NA>
#> 61          ST14                     <NA>
#> 62          <NA> Figure 1a (published v2)
#> 63           ST6                Figure 1c
#> 64          <NA> Figure 1a (published v2)
#> 65           ST4 Figure 1a (published v3)
#> 66           ST4                Figure 1a
#> 67          <NA> Figure 1a (published v2)
#> 68          ST15                     <NA>
#> 69           ST4                Figure 1a
#> 70          ST14                     <NA>
#> 71          ST11                     <NA>
#> 72           ST6                Figure 1c
#> 73           ST4                Figure 1a
#> 74           ST4                Figure 1a
#> 75          ST11                     <NA>
#> 76           ST4 Figure 1a (published v3)
#> 77          ST11                     <NA>
#> 78          <NA> Figure 1a (published v2)
#> 79          <NA> Figure 1a (published v2)
#> 80          ST15                     <NA>
#> 81          ST11                     <NA>
#> 82          <NA>                Figure S3
#> 83           ST6                Figure 1c
#> 84          <NA> Figure 1a (published v2)
#> 85           ST4 Figure 1a (published v3)
#> 86           ST4                Figure 1a
#> 87          <NA>                Figure S4
#> 88           ST4 Figure 1a (published v3)
#> 89           ST4 Figure 1a (published v3)
#> 90          <NA>                Figure S4
#> 91           ST4 Figure 1a (published v3)
#> 92          <NA>                Figure S2
#> 93           ST4                Figure 1a
#> 94          <NA>                Figure S2
#> 95           ST6                Figure 1c
#> 96          ST15                     <NA>
#> 97           ST6                Figure 1c
#> 98          ST11                     <NA>
#> 99          <NA>                Figure S2
#> 100         <NA> Figure 1a (published v2)
#> 101         ST11                     <NA>
#> 102         ST15                     <NA>
#> 103          ST6                Figure 1c
#> 104          ST4 Figure 1a (published v3)
#> 105         ST14                     <NA>
#> 106         ST15                     <NA>
#> 107          ST4 Figure 1a (published v3)
#> 108         ST12                     <NA>
#> 109         <NA>                Figure S3
#> 110         ST15                     <NA>
#> 111         ST14                     <NA>
#> 112          ST4 Figure 1a (published v3)
#> 113          ST6                Figure 1c
#> 114          ST4                Figure 1a
#> 115         ST12                     <NA>
#> 116         <NA>                Figure S2
#> 117         ST11                     <NA>
#> 118         ST12                     <NA>
#> 119          ST6                Figure 1c
#> 120         <NA>                Figure S2
#> 121         <NA> Figure 1a (published v2)
#> 122         ST12                     <NA>
#> 123         <NA>                Figure S3
#> 124         <NA> Figure 1a (published v2)
#> 125         <NA> Figure 1a (published v2)
#> 126         ST12                     <NA>
#> 127          ST4                Figure 1a
#> 128         <NA> Figure 1a (published v2)
#> 129          ST4 Figure 1a (published v3)
#> 130          ST6                Figure 1c
#> 131          ST4                Figure 1a
#> 132          ST4                Figure 1a
#>                                                                                           source_file
#> 1                                                                      output/mrcoloc_supplement.xlsx
#> 2                                                                      output/mrcoloc_supplement.xlsx
#> 3                                                                      output/mrcoloc_supplement.xlsx
#> 4   medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 5                                                                       figures/fig1a_forest_main.pdf
#> 6                                                                      output/mrcoloc_supplement.xlsx
#> 7                                                                      output/mrcoloc_supplement.xlsx
#> 8                                                                      output/mrcoloc_supplement.xlsx
#> 9                                                                      output/mrcoloc_supplement.xlsx
#> 10                                                                     output/mrcoloc_supplement.xlsx
#> 11                                                                     output/mrcoloc_supplement.xlsx
#> 12                                                                     output/mrcoloc_supplement.xlsx
#> 13  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 14                                                                      figures/fig1a_forest_main.pdf
#> 15                                                                     output/mrcoloc_supplement.xlsx
#> 16                                                                     output/mrcoloc_supplement.xlsx
#> 17                                                                     output/mrcoloc_supplement.xlsx
#> 18                                                                     output/mrcoloc_supplement.xlsx
#> 19                                                                      figures/fig1a_forest_main.pdf
#> 20  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 21                                                                     output/mrcoloc_supplement.xlsx
#> 22  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 23                                                                     output/mrcoloc_supplement.xlsx
#> 24                                                          work/supplementary_figure_source_data.rds
#> 25                                                                     output/mrcoloc_supplement.xlsx
#> 26                                                                     output/mrcoloc_supplement.xlsx
#> 27                                                                     output/mrcoloc_supplement.xlsx
#> 28                                                                     output/mrcoloc_supplement.xlsx
#> 29                                                          work/supplementary_figure_source_data.rds
#> 30                                                          work/supplementary_figure_source_data.rds
#> 31                                                                     output/mrcoloc_supplement.xlsx
#> 32                                                                     output/mrcoloc_supplement.xlsx
#> 33                                                                      figures/fig1a_forest_main.pdf
#> 34                                                                     output/mrcoloc_supplement.xlsx
#> 35                                                                     output/mrcoloc_supplement.xlsx
#> 36                                                                     output/mrcoloc_supplement.xlsx
#> 37  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 38                                                          work/supplementary_figure_source_data.rds
#> 39                                                                     output/mrcoloc_supplement.xlsx
#> 40                                                                     output/mrcoloc_supplement.xlsx
#> 41                                                                     output/mrcoloc_supplement.xlsx
#> 42                                                                     output/mrcoloc_supplement.xlsx
#> 43                                                          work/supplementary_figure_source_data.rds
#> 44                                                                      figures/fig1a_forest_main.pdf
#> 45                                                                     output/mrcoloc_supplement.xlsx
#> 46  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 47                                                                     output/mrcoloc_supplement.xlsx
#> 48                                                                      figures/fig1a_forest_main.pdf
#> 49                                                                     output/mrcoloc_supplement.xlsx
#> 50                                                                      figures/fig1a_forest_main.pdf
#> 51                                                                     output/mrcoloc_supplement.xlsx
#> 52                                                                     output/mrcoloc_supplement.xlsx
#> 53                                                                     output/mrcoloc_supplement.xlsx
#> 54                                                          work/supplementary_figure_source_data.rds
#> 55                                                                     output/mrcoloc_supplement.xlsx
#> 56                                                                      figures/fig1a_forest_main.pdf
#> 57                                                                     output/mrcoloc_supplement.xlsx
#> 58                                                                     output/mrcoloc_supplement.xlsx
#> 59                                                                      figures/fig1a_forest_main.pdf
#> 60                                                                     output/mrcoloc_supplement.xlsx
#> 61                                                                     output/mrcoloc_supplement.xlsx
#> 62                                                                      figures/fig1a_forest_main.pdf
#> 63                                                                     output/mrcoloc_supplement.xlsx
#> 64                                                                      figures/fig1a_forest_main.pdf
#> 65  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 66                                                                     output/mrcoloc_supplement.xlsx
#> 67                                                                      figures/fig1a_forest_main.pdf
#> 68                                                                     output/mrcoloc_supplement.xlsx
#> 69                                                                     output/mrcoloc_supplement.xlsx
#> 70                                                                     output/mrcoloc_supplement.xlsx
#> 71                                                                     output/mrcoloc_supplement.xlsx
#> 72                                                                     output/mrcoloc_supplement.xlsx
#> 73                                                                     output/mrcoloc_supplement.xlsx
#> 74                                                                     output/mrcoloc_supplement.xlsx
#> 75                                                                     output/mrcoloc_supplement.xlsx
#> 76  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 77                                                                     output/mrcoloc_supplement.xlsx
#> 78                                                                      figures/fig1a_forest_main.pdf
#> 79                                                                      figures/fig1a_forest_main.pdf
#> 80                                                                     output/mrcoloc_supplement.xlsx
#> 81                                                                     output/mrcoloc_supplement.xlsx
#> 82                                                          work/supplementary_figure_source_data.rds
#> 83                                                                     output/mrcoloc_supplement.xlsx
#> 84                                                                      figures/fig1a_forest_main.pdf
#> 85  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 86                                                                     output/mrcoloc_supplement.xlsx
#> 87                                                          work/supplementary_figure_source_data.rds
#> 88  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 89  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 90                                                          work/supplementary_figure_source_data.rds
#> 91  medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 92                                                          work/supplementary_figure_source_data.rds
#> 93                                                                     output/mrcoloc_supplement.xlsx
#> 94                                                          work/supplementary_figure_source_data.rds
#> 95                                                                     output/mrcoloc_supplement.xlsx
#> 96                                                                     output/mrcoloc_supplement.xlsx
#> 97                                                                     output/mrcoloc_supplement.xlsx
#> 98                                                                     output/mrcoloc_supplement.xlsx
#> 99                                                          work/supplementary_figure_source_data.rds
#> 100                                                                     figures/fig1a_forest_main.pdf
#> 101                                                                    output/mrcoloc_supplement.xlsx
#> 102                                                                    output/mrcoloc_supplement.xlsx
#> 103                                                                    output/mrcoloc_supplement.xlsx
#> 104 medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 105                                                                    output/mrcoloc_supplement.xlsx
#> 106                                                                    output/mrcoloc_supplement.xlsx
#> 107 medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 108                                                                    output/mrcoloc_supplement.xlsx
#> 109                                                         work/supplementary_figure_source_data.rds
#> 110                                                                    output/mrcoloc_supplement.xlsx
#> 111                                                                    output/mrcoloc_supplement.xlsx
#> 112 medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 113                                                                    output/mrcoloc_supplement.xlsx
#> 114                                                                    output/mrcoloc_supplement.xlsx
#> 115                                                                    output/mrcoloc_supplement.xlsx
#> 116                                                         work/supplementary_figure_source_data.rds
#> 117                                                                    output/mrcoloc_supplement.xlsx
#> 118                                                                    output/mrcoloc_supplement.xlsx
#> 119                                                                    output/mrcoloc_supplement.xlsx
#> 120                                                         work/supplementary_figure_source_data.rds
#> 121                                                                     figures/fig1a_forest_main.pdf
#> 122                                                                    output/mrcoloc_supplement.xlsx
#> 123                                                         work/supplementary_figure_source_data.rds
#> 124                                                                     figures/fig1a_forest_main.pdf
#> 125                                                                     figures/fig1a_forest_main.pdf
#> 126                                                                    output/mrcoloc_supplement.xlsx
#> 127                                                                    output/mrcoloc_supplement.xlsx
#> 128                                                                     figures/fig1a_forest_main.pdf
#> 129 medRxiv v3 media-1.xlsx (sha256 d6f2f2be956395c3f795ed4c8dec05143690dde098a5ac8c033ec69770a56b8f)
#> 130                                                                    output/mrcoloc_supplement.xlsx
#> 131                                                                    output/mrcoloc_supplement.xlsx
#> 132                                                                    output/mrcoloc_supplement.xlsx
#>     source_row_id
#> 1               9
#> 2              14
#> 3              11
#> 4              15
#> 5               9
#> 6               9
#> 7               7
#> 8               5
#> 9               9
#> 10              6
#> 11              7
#> 12              9
#> 13             13
#> 14             12
#> 15             10
#> 16             19
#> 17             10
#> 18              8
#> 19              5
#> 20             17
#> 21             15
#> 22              4
#> 23             14
#> 24              7
#> 25              8
#> 26             12
#> 27             15
#> 28             10
#> 29              3
#> 30              1
#> 31              5
#> 32             13
#> 33             13
#> 34             15
#> 35             21
#> 36             11
#> 37             12
#> 38              2
#> 39              7
#> 40             12
#> 41              5
#> 42             10
#> 43              6
#> 44             11
#> 45              4
#> 46             10
#> 47             13
#> 48              1
#> 49              7
#> 50             14
#> 51              4
#> 52              4
#> 53             19
#> 54              2
#> 55             13
#> 56              2
#> 57             11
#> 58             14
#> 59             16
#> 60             10
#> 61              6
#> 62             17
#> 63             17
#> 64              4
#> 65              9
#> 66             12
#> 67             15
#> 68             14
#> 69             18
#> 70              8
#> 71              5
#> 72             13
#> 73              5
#> 74             11
#> 75             12
#> 76              7
#> 77             11
#> 78              7
#> 79             20
#> 80             12
#> 81             13
#> 82              5
#> 83              6
#> 84             10
#> 85             11
#> 86              6
#> 87              1
#> 88              5
#> 89              3
#> 90              2
#> 91              6
#> 92              3
#> 93             17
#> 94              1
#> 95             10
#> 96              4
#> 97             18
#> 98              4
#> 99              5
#> 100             8
#> 101            14
#> 102             6
#> 103            16
#> 104             8
#> 105            14
#> 106            13
#> 107            14
#> 108            11
#> 109             6
#> 110             9
#> 111            15
#> 112            18
#> 113             7
#> 114             8
#> 115             7
#> 116             4
#> 117             8
#> 118             6
#> 119            20
#> 120             8
#> 121             6
#> 122             5
#> 123             4
#> 124            19
#> 125             3
#> 126            12
#> 127             9
#> 128            18
#> 129            16
#> 130             8
#> 131             4
#> 132            16
#>                                                      source_row_hash
#> 1   b19c4b281a14842e2a5dfd205949a7195c16693ab62e8216834ed7dfe633b433
#> 2   ddb3ef4834e875b4aec74cd583a93a695607e494b1e60b11440d2b504466e404
#> 3   2bd4d1938e54d1b1cd99cbecd62a2bb1719820e43624cfc405064c5b2cd288e7
#> 4   a12b1b9b15efe0ba47b80878e90ef52a5188535479aa6803abf61fd7549cb0bf
#> 5   2e61c51f1399dd67268f3d41bfb65ea578fcfb1baad899d51d507cd192e3f8ab
#> 6   803578a3edea4665cd6e36733b82b8df967fc485ec09c58dc9c9438c5d4be71a
#> 7   f4f635af34e19229e23e97f80c67ef652d9401ab544c8d00f2c8bb95d0d3ddff
#> 8   2ab8153d9a716d7e81bca9b56d04b4a0a0ac037ee755da4e186d4b374d40b1c7
#> 9   1d547751d79353ce1b4bc189cf4ac6f557d60d79975b2ee5003a600bf57e07dd
#> 10  54308623d9d9e3f43a39a34dcac90545e2a3aedb9655829b4fad273228eadfb9
#> 11  009ed2c2eef1e582172511d1fe18cb4aa0de4f276ad8633a65610dee2fb42d48
#> 12  81138ca3027007cf55154db502138f4523a21896160c2ab648fc71b8e5bc5d59
#> 13  1787a1929a3f2741b12127ee7a86bf23209468f7f7d262f0cce12eeaf2904e6f
#> 14  bc011440fa8b3b188f0562a1030566a1aa702f506ad64081bd6f1a760a927b32
#> 15  ca7454bb4c3aa41461538f0bb3df8e47a0941a4ef6c7de7eb465aa659b2696e2
#> 16  74c35ff984dc9e0995645caeda464672eda1cfea94d9f20ddf07a6c0b3035f98
#> 17  9a9017dcd3ad2d3d211fece1ce1c4a1731689e4f6fe51137567b4d0bce6436e6
#> 18  93e4293e3050518546f70147e2b287e1f244c8d0813d2ba5fee85278a1c8d772
#> 19  97dcb37cc3bcb73fb29814fd12e09ef75d7363990514e77f79770a2ae07c63ad
#> 20  700bfa2f6ae13bb1ca68fbff31fa26d1e079a3400fe87105958ab29566dfabd6
#> 21  5ad98c8949e284d38853a82ed3b5f17e1117484bc4b60fe837ff032d4a0c8429
#> 22  2024587f7f2cec7b69602b17acd40e4c442eb213d595eef56cae2ba3b09fc812
#> 23  939f494d86876481c201cbe4d6ad99128a4ec2b1cf011843ca8d9f583406072f
#> 24  31135654f944e7a4d3f99832d615c045a8b24e8dd79a88b8253936e0c6fac8a0
#> 25  a9b6f15e8811c8606e4d32f053b955c29b85554045dc4344fd96cb6801f2996f
#> 26  0e740f2359c4acd21435eb768e44f9913340a134754b5a1047037e5d6bf4d893
#> 27  c48b87c7af030d0a9eb447fe941e9db665c3f1cfe52d49eb55b8f0c2b41a5692
#> 28  e33331f4b7e5e334c1470865ed9ff0073e10ad30a9efc88d9cd0efefcc6369ad
#> 29  8c81169dedfd7fdf2b2148cde31ffffa0a8d78bf33d04df2286047a7371b7d22
#> 30  0ef31ea8135fb03652d7ee301cfaef84573ef0b3ed5c8b592650c46077d8f48f
#> 31  847242d319ba0e54c923de4e4a556bf6c3183fe1d7238ea636cb4bd0d11a4f40
#> 32  8157d767993b20cc2aa4e7799aef1663ef58d6d12fa1b1041054a9f557bfe257
#> 33  9afdb6bff15895e9dda664ee96a6f0e085cea14db4e59b5e58e8ef32c47e7e15
#> 34  e9fc268e2a1f91d8fd30a340bf11f14e2ddea80a2a74fde2a1bafbff5af98d9e
#> 35  a95ceecbe8cb9a689b1660b3c89b7d5982513db54f4352256ae92185bce296ce
#> 36  357412649a788b5d0e2e43be6aa675a9626d4f3b21b7d41b6bc9505f549dae3d
#> 37  4d5d162a501564fbb9c409f33e4d02c32e5acf18c698448dd2cc74414a14b295
#> 38  eb84089ce817eb25eece928fcdbc01c3ecc23c88ecb7a906d53d33d933406ac2
#> 39  c03e281c843c4e8d031937b746e1d4c902e11d461aaa6954ad7249c529203560
#> 40  1bded626f18b3ee57792ff444a5574fba6660d91a678d684273de34a8bec9619
#> 41  687c7776ac6e30264d6c5e05ab3ba233ca81ee7f6bc355fe67e91725ef347b00
#> 42  75729eb14cf32b54ca6412049656c67dbd11b022d9cfbb72d29dd8f731b39b48
#> 43  61d4ca9f8c68dbed864bd2fd711dccbeedd66f7dc9ebc38fec7f2e563e30ee14
#> 44  9b8283215f0e689f7d343ff173a1861705b7bf34e04d214acd1d21f3bc061d30
#> 45  d124e54a1decfe9d2c442ad11072e8f0e94dc29f90b71520e71de9f2cfd334bb
#> 46  1cfb1d078f7dc85db046534eecc43afa3b1ae09ae995b07520fceee666cdb78e
#> 47  f4944590f55466f0440ad4a84ab502a53b14e7d3c49fe02fbaa921dcfa324911
#> 48  f300af0a776bffc8ea36d291404a9aab985588785d9a040f5ced7a70d600a0d9
#> 49  1b8b0d353f252c213843248cf91ee20a020b8f59fb631763702601fbbc1bd163
#> 50  13bc2a671622c5108fd3f8e5cf55b2cc8fe2a90f94d35ae2c17e7d25684e83c4
#> 51  13bfc8519c4b8981b848d15f737e26adbc631b4f477f03e722d63461f7a75d18
#> 52  9f2f5bea68923a4ad3cf1a747665d5998cfeba270445e44c731dbd15b0f67942
#> 53  18f248643053cee292333eca914fecd5d45b6546e33d2b85d9663b9103a946cb
#> 54  973c82785ce0bfd47bc701b14d2e87a00202468802adfde577047a9c2452d3d5
#> 55  9c354c0b2aed7769b53d289b72db66846e0026ddb45f4594d18d241617edf064
#> 56  d9992894c54b15119922b498f68e192b72d41abe648edd8d5c5b3be595b65b78
#> 57  d7b68dfeee1dd99dd188018e9f67087fe3744c1c4baa397e620212629ca6f354
#> 58  d23861912517e30ef6cdb8e3d79867c4effc739ddbf091fb9b46009e617823b8
#> 59  07ed7dc3d58ddd0a616bcc8f5b02d3692a215fa24b4013c5da2376acc21bb0fc
#> 60  60a151f0b2046624ac39a95661c002801544e62ba78d2d20a8dc011a27571692
#> 61  c96ec640d6c5bc95b8449837f954f664c459185875e406ea51787cbd0bb7d719
#> 62  3fd4a4f82fa2a517c083b5a99e8ae413a437ca076b2bbe1fd9accc1c0c59381a
#> 63  90d9291c787db634af1d7f87c788ead8fcbc2e388fdae67f1dc8bab4f0561300
#> 64  cf7e87d572d6b8c3b428451ffd8b91c2e105b59c4928e7fdd5ebe0562a405975
#> 65  4e6fea5b81aaf024b3afecdfc75e126e0ec10e28acc05dc45bccad79a0614f48
#> 66  a53d944b76ebd51de1936486d0f5b578f518427e9778364eca20adbb1fb3fb30
#> 67  79d749aadd14270579e6120e54a3116cc8fb7377e66196e27af0bb344aed2f57
#> 68  57e6cb870a8a335f7d1412b6427bc966af6dbc899191f2c9955dc82216452d7d
#> 69  537dab770a0898d245855ad1e9bbbc108eaa697b88883a892750082542d44497
#> 70  de6664a658ff2ae59788cf1e51dfed6cb68b0b00a76601174bae2c2bf7e00c42
#> 71  65a80ec737038fa7fd374bdf6bc54d65e19a492606b6a357f29346a79ee33a82
#> 72  bebb6477f0f9ef85b3f616ad6a64c68e571e42a12de6e1c0fd78ffee73305cce
#> 73  9be16e2e97f9b1db33842caf0b90692e5c748eb62c47b8ce8cf394053383b881
#> 74  ceddcdd94c05ffdcf5e8df07ebf9c20c65310a7511b1972f7d1325811d1572b6
#> 75  c98d7f4a670f7fa5bc79390e6db1425fd7ebacfe093596964d0f2a74adce0706
#> 76  d3a327667af5ab9be12ac0a7a4370592adfe43b297d54e0315518532ca25e32b
#> 77  817179a1979cd8a2df5fcb93a16366ab196c72fe84d6547864af9e011425b1d9
#> 78  0672b756db9e92f1512a8416226215dd293879b820222fa05925e0291226942f
#> 79  291fa11f64904ffccb3dc1930f2692222362e9b9009d2289ee7c7911a49d773e
#> 80  fd846c4bcd1cd97a7575ffb03a07643b366b02fd631291f33cb31e1ddc64b180
#> 81  08cefeea2ba3445540ff0b9ecdc6e4d9c3627200d42b68ab4cdc2eb8eb94860c
#> 82  d1320d4daef557c8adacf66a533e5d493bff8fe149242d8c85d606cb8ca86eed
#> 83  23718ea91bfba75cdf8c1eddd62f05021c6f899f377e2e676b276b1d06585818
#> 84  72ad66c2549fd4ec8bb87d979fe0ba8f5f8c72854fe082f54fd2522e73d2be1e
#> 85  a3810b91dfae9127e75927d57e828e9c96d1a8df06e231e7cd43a557aaa42bed
#> 86  6110f7ad22875693d97256c793663588ef4ee85bf63d505acba83bc9a7ce1c61
#> 87  bd76b76e2c511937dd942e559aa82b263b675be026d974b1fa9adefb6338d23b
#> 88  050a687c51de495093670b2569b80ac1a7bf456f9504b31bf1de6fac4de41e08
#> 89  4385ffab3218340232bead85970b254ded79a8a0243aac40b5f8a91bbfe5a33c
#> 90  1fb002dfd65f4fadb4a178f3c5598cb06d51f7791fc7db6dc8ef39267d83dbc9
#> 91  e77f2e3655d235c8095362987fdca104ba871cc55356767e1eb956c20506347c
#> 92  44d2ed573dff03414fc05213f7040a9b1a65837a3f117a64478b52a5c750a4d8
#> 93  275df79737485f5649cbbf588dcbb9cad5d4ac3b38d745b6e2438c720afe57d4
#> 94  c6a650f932a76533739a075acf813e07a6154f8f8892a5b2c47a93d92457876f
#> 95  16ccdc0d5abce3fbafe2c0928aad4c104c92d9110b75ff6d38f76bfd4a1b3bdb
#> 96  180e1a1178579141e2c1809f9622783dd838ac8f3b4f533eec0c528b2a4a0b81
#> 97  21975d0840a0c96b8296db58b3440c28a2fadf88c2f9c9ed7f07ed526792cad5
#> 98  9d0915842f196b093d7092f125f4860bfc48b42c301d2312686c2b1f03dafaa6
#> 99  cf90e57a7a758cce1dd46a868c3e780d58adbb91f232dce35ec627baa9cb63f6
#> 100 fd52b920b65490d55879f9d25869127f67259768f71e4bb4ebcb009949aa7ca9
#> 101 878515af46d08a0d43361a92e125649801e5ef2c27608acce5b940874f1d6450
#> 102 5e390947b88d0dd658e0c86d278a36772ad786a3d5d2772dcd960979758e505e
#> 103 6359d4180465b0bbd5435aee10877b086bfb6a5469899aa2efa43ea988976ed6
#> 104 17a1b7c0e7950c61beba4fe3ee333db7d191e5e1a4c3aea089147b9d04b02f81
#> 105 7b5e7f8d7be98880e562dca063759812be17876bb7194bef9e5ab0cf9a51ecbe
#> 106 139a0d6a9ae1432969dbf8ca9d828911407eafea903cfe33a474da07ee1e79e4
#> 107 42977270323653291ea818d631928f70fe8f97774ba56e29f71916d590fba1e6
#> 108 f0d87f4734f2f12a8810b081c36f3bfd64b986d62d9865944abc3a2ba787bddd
#> 109 a0837f3f34460c2aa403257023dc51e711b248a3cf9832e38b31a9cf07804639
#> 110 f2b82635492216c0d067465b266bc246414f099f14347376f3e327ade3e3846b
#> 111 92c6060517bd07f20dc78f58636e2c32400529c80e694be027921afcf578b75b
#> 112 4c4b2f83c66e241b0f4c51fad7ab40b1621d68013a50e2db94baebc8ee8800f7
#> 113 984a0834dee0656a2a5da56337295147cb391918802d40a253caa940e5fa73d5
#> 114 e709234cea2fba720480e12d49ea4b0efdff847bd8b2b5bcdaf7868b686581e8
#> 115 b50e666c1dbad6fff79bb5966f29d67c8449a436c13ebe4df346ea636d890eef
#> 116 533faf872a6009526c2df5a3154db11b5629c5e61c8a31573e4bc6ba023cf7be
#> 117 ae88cf62092b2fc430c3db02ec66cb491a9ac54af7f45428e47d092a268ff1b2
#> 118 a5583f76e399a818f9e4b1d214e8b5f3f9b717f00b629c1559566b85df93dcfa
#> 119 4355fd0f9b9bb05a47b98a1430c49658f4d2eb43006c69684167a56c0236ef06
#> 120 c08ee0a96a0a0a5ed68b0c4077f5cff876f49795ac6ab6e8a961fc9dd35c967b
#> 121 f1145fedebe3949c1afb01d4b4fe9bc51d64ddddcbd85fe63b20d6f73a187aef
#> 122 e34f3bed9df5c71d42eef04ccb7d9b761af406a4b8130788cc4d6af0bd9401e1
#> 123 225f69598e1f67c67f5f22ec089f14017f18e067312cacbe8ce5b9cbc74bc68e
#> 124 448badc4a6237677bc322989ef8e6aa3e51da99f29527b5e2f6b8bcb05b38a93
#> 125 6476d8143ad18230bcb024948de15ea7cd0b1bac85f85ed88adfbbcebf891324
#> 126 272af645eb215015ada34946b3eeb84d72ddb761f45134ca66f7af4c8154e0cd
#> 127 2d32014695f668a5dec151aa904f2054b4bd5b4f9ab09cb03110a5d04b957b89
#> 128 eeb446d8dc5aa6897333ded10fadbef95b038eeb50051bc1306fa845c795fa50
#> 129 8f73f46b0536ead0c30c2d2544bbfdf2f8bbe354b37e046ddf907dc4b3f37b22
#> 130 c5ab431b143ab60a2fd8273e6daaa4488d2b2842b1af5c08379c1171ba723d21
#> 131 21943fb91fc2cedf4eaa675cc1eac20ee3572869c574a3bde1271ffa35f2c126
#> 132 ce41246e6dff43c82f95377dbc821f45aac9060da056a1403da013ed48f5100e
#>                              value_origin                      pos_value_origin
#> 1   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 2   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 3   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 4   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 5   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 6   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 7   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 8   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 9   EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 10  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 11  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 12  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 13  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 14  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 15  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 16  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 17  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 18  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 19  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 20  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 21  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 22  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 23  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 24  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 25  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 26  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 27  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 28  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 29  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 30  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 31  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 32  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 33  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 34  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 35  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 36  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 37  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 38  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 39  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 40  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 41  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 42  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 43  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 44  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 45  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 46  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 47  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 48  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 49  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 50  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 51  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 52  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 53  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 54  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 55  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 56  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 57  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 58  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 59  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 60  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 61  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 62  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 63  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 64  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 65  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 66  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 67  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 68  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 69  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 70  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 71  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 72  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 73  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 74  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 75  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 76  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 77  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 78  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 79  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 80  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 81  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 82  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 83  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 84  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 85  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 86  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 87  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 88  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 89  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 90  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 91  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 92  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 93  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 94  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 95  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 96  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 97  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 98  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 99  EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 100 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 101 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 102 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 103 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 104 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 105 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 106 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 107 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 108 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 109 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 110 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 111 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 112 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 113 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 114 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 115 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 116 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 117 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 118 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 119 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 120 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 121 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 122 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 123 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 124 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 125 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 126 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 127 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 128 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 129 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 130 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 131 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#> 132 EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS EXACTLY_RECOMPUTED_FROM_AUTHOR_COUNTS
#>     relative_success_origin                             analysis_scope
#> 1           AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 2           AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 3           AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 4           AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 5           AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 6           AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 7           AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 8           AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 9           AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 10          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 11          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 12          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 13          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 14          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 15          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 16          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 17          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 18          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 19          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 20          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 21          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 22          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 23          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 24          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 25          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 26          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 27          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 28          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 29          AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 30          AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 31          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 32          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 33          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 34          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 35          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 36          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 37          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 38          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 39          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 40          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 41          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 42          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 43          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 44          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 45          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 46          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 47          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 48          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 49          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 50          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 51          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 52          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 53          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 54          AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 55          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 56          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 57          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 58          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 59          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 60          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 61          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 62          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 63          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 64          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 65          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 66          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 67          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 68          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 69          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 70          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 71          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 72          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 73          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 74          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 75          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 76          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 77          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 78          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 79          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 80          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 81          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 82          AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 83          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 84          AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 85          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 86          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 87          AUTHOR_REPORTED            Background-universe sensitivity
#> 88          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 89          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 90          AUTHOR_REPORTED            Background-universe sensitivity
#> 91          AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 92          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 93          AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 94          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 95          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 96          AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 97          AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 98          AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 99          AUTHOR_REPORTED                Therapeutic-area enrichment
#> 100         AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 101         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 102         AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 103         AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 104         AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 105         AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 106         AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 107         AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 108         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 109         AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 110         AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 111         AUTHOR_REPORTED Leave-one-therapeutic-area-out sensitivity
#> 112         AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 113         AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 114         AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 115         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 116         AUTHOR_REPORTED                Therapeutic-area enrichment
#> 117         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 118         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 119         AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 120         AUTHOR_REPORTED                Therapeutic-area enrichment
#> 121         AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 122         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 123         AUTHOR_REPORTED       Clinical phase-transition enrichment
#> 124         AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 125         AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 126         AUTHOR_REPORTED      Per-therapeutic-area relative success
#> 127         AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 128         AUTHOR_REPORTED Published v2 Figure 1a clinical enrichment
#> 129         AUTHOR_REPORTED Published v3 Figure 1a clinical enrichment
#> 130         AUTHOR_REPORTED        Figure 1c protein-family enrichment
#> 131         AUTHOR_REPORTED              Figure 1a clinical enrichment
#> 132         AUTHOR_REPORTED              Figure 1a clinical enrichment
#>               transition       transition_raw
#> 1       Phase I → Launch       Phase I-Launch
#> 2       Phase I → Launch       Phase I-Launch
#> 3       Phase I → Launch       Phase I-Launch
#> 4       Phase I → Launch       Phase I-Launch
#> 5       Phase I → Launch       Phase I-Launch
#> 6       Phase I → Launch       Phase I-Launch
#> 7       Phase I → Launch       Phase I-Launch
#> 8       Phase I → Launch       Phase I-Launch
#> 9       Phase I → Launch       Phase I-Launch
#> 10      Phase I → Launch       Phase I-Launch
#> 11      Phase I → Launch       Phase I-Launch
#> 12      Phase I → Launch       Phase I-Launch
#> 13      Phase I → Launch       Phase I-Launch
#> 14      Phase I → Launch       Phase I-Launch
#> 15      Phase I → Launch       Phase I-Launch
#> 16      Phase I → Launch       Phase I-Launch
#> 17      Phase I → Launch       Phase I-Launch
#> 18      Phase I → Launch       Phase I-Launch
#> 19      Phase I → Launch       Phase I-Launch
#> 20      Phase I → Launch       Phase I-Launch
#> 21      Phase I → Launch       Phase I-Launch
#> 22      Phase I → Launch       Phase I-Launch
#> 23      Phase I → Launch       Phase I-Launch
#> 24      Phase I → Launch       Phase I-Launch
#> 25      Phase I → Launch       Phase I-Launch
#> 26      Phase I → Launch       Phase I-Launch
#> 27      Phase I → Launch       Phase I-Launch
#> 28      Phase I → Launch       Phase I-Launch
#> 29              II → III             II > III
#> 30       Preclinical → I      Preclinical > I
#> 31      Phase I → Launch       Phase I-Launch
#> 32      Phase I → Launch       Phase I-Launch
#> 33      Phase I → Launch       Phase I-Launch
#> 34      Phase I → Launch       Phase I-Launch
#> 35      Phase I → Launch       Phase I-Launch
#> 36      Phase I → Launch       Phase I-Launch
#> 37      Phase I → Launch       Phase I-Launch
#> 38      Phase I → Launch       Phase I-Launch
#> 39      Phase I → Launch       Phase I-Launch
#> 40      Phase I → Launch       Phase I-Launch
#> 41      Phase I → Launch       Phase I-Launch
#> 42      Phase I → Launch       Phase I-Launch
#> 43      Phase I → Launch       Phase I-Launch
#> 44      Phase I → Launch       Phase I-Launch
#> 45      Phase I → Launch       Phase I-Launch
#> 46      Phase I → Launch       Phase I-Launch
#> 47      Phase I → Launch       Phase I-Launch
#> 48      Phase I → Launch       Phase I-Launch
#> 49      Phase I → Launch       Phase I-Launch
#> 50      Phase I → Launch       Phase I-Launch
#> 51      Phase I → Launch       Phase I-Launch
#> 52      Phase I → Launch       Phase I-Launch
#> 53      Phase I → Launch       Phase I-Launch
#> 54                I → II               I > II
#> 55      Phase I → Launch       Phase I-Launch
#> 56      Phase I → Launch       Phase I-Launch
#> 57      Phase I → Launch       Phase I-Launch
#> 58      Phase I → Launch       Phase I-Launch
#> 59      Phase I → Launch       Phase I-Launch
#> 60      Phase I → Launch       Phase I-Launch
#> 61      Phase I → Launch       Phase I-Launch
#> 62      Phase I → Launch       Phase I-Launch
#> 63      Phase I → Launch       Phase I-Launch
#> 64      Phase I → Launch       Phase I-Launch
#> 65      Phase I → Launch       Phase I-Launch
#> 66      Phase I → Launch       Phase I-Launch
#> 67      Phase I → Launch       Phase I-Launch
#> 68      Phase I → Launch       Phase I-Launch
#> 69      Phase I → Launch       Phase I-Launch
#> 70      Phase I → Launch       Phase I-Launch
#> 71      Phase I → Launch       Phase I-Launch
#> 72      Phase I → Launch       Phase I-Launch
#> 73      Phase I → Launch       Phase I-Launch
#> 74      Phase I → Launch       Phase I-Launch
#> 75      Phase I → Launch       Phase I-Launch
#> 76      Phase I → Launch       Phase I-Launch
#> 77      Phase I → Launch       Phase I-Launch
#> 78      Phase I → Launch       Phase I-Launch
#> 79      Phase I → Launch       Phase I-Launch
#> 80      Phase I → Launch       Phase I-Launch
#> 81      Phase I → Launch       Phase I-Launch
#> 82  Preclinical → Launch Preclinical > Launch
#> 83      Phase I → Launch       Phase I-Launch
#> 84      Phase I → Launch       Phase I-Launch
#> 85      Phase I → Launch       Phase I-Launch
#> 86      Phase I → Launch       Phase I-Launch
#> 87      Phase I → Launch       Phase I-Launch
#> 88      Phase I → Launch       Phase I-Launch
#> 89      Phase I → Launch       Phase I-Launch
#> 90      Phase I → Launch       Phase I-Launch
#> 91      Phase I → Launch       Phase I-Launch
#> 92      Phase I → Launch       Phase I-Launch
#> 93      Phase I → Launch       Phase I-Launch
#> 94      Phase I → Launch       Phase I-Launch
#> 95      Phase I → Launch       Phase I-Launch
#> 96      Phase I → Launch       Phase I-Launch
#> 97      Phase I → Launch       Phase I-Launch
#> 98      Phase I → Launch       Phase I-Launch
#> 99      Phase I → Launch       Phase I-Launch
#> 100     Phase I → Launch       Phase I-Launch
#> 101     Phase I → Launch       Phase I-Launch
#> 102     Phase I → Launch       Phase I-Launch
#> 103     Phase I → Launch       Phase I-Launch
#> 104     Phase I → Launch       Phase I-Launch
#> 105     Phase I → Launch       Phase I-Launch
#> 106     Phase I → Launch       Phase I-Launch
#> 107     Phase I → Launch       Phase I-Launch
#> 108     Phase I → Launch       Phase I-Launch
#> 109           I → Launch           I > Launch
#> 110     Phase I → Launch       Phase I-Launch
#> 111     Phase I → Launch       Phase I-Launch
#> 112     Phase I → Launch       Phase I-Launch
#> 113     Phase I → Launch       Phase I-Launch
#> 114     Phase I → Launch       Phase I-Launch
#> 115     Phase I → Launch       Phase I-Launch
#> 116     Phase I → Launch       Phase I-Launch
#> 117     Phase I → Launch       Phase I-Launch
#> 118     Phase I → Launch       Phase I-Launch
#> 119     Phase I → Launch       Phase I-Launch
#> 120     Phase I → Launch       Phase I-Launch
#> 121     Phase I → Launch       Phase I-Launch
#> 122     Phase I → Launch       Phase I-Launch
#> 123         III → Launch         III > Launch
#> 124     Phase I → Launch       Phase I-Launch
#> 125     Phase I → Launch       Phase I-Launch
#> 126     Phase I → Launch       Phase I-Launch
#> 127     Phase I → Launch       Phase I-Launch
#> 128     Phase I → Launch       Phase I-Launch
#> 129     Phase I → Launch       Phase I-Launch
#> 130     Phase I → Launch       Phase I-Launch
#> 131     Phase I → Launch       Phase I-Launch
#> 132     Phase I → Launch       Phase I-Launch
#>                                         background_universe therapeutic_area
#> 1   UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 2                             Minikel clinical T-I universe              ALL
#> 3   UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 4                              Measured proteins background              ALL
#> 5                             Minikel clinical T-I universe              ALL
#> 6                              Measured proteins background              ALL
#> 7   UNIVERSE 1: All Phase-I-entered TIs (measured proteins)        metabolic
#> 8        UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 9        UNIVERSE 2: Phase-I-entered + ANY genetic evidence      respiratory
#> 10  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)   cardiovascular
#> 11                             Measured proteins background              ALL
#> 12  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)      respiratory
#> 13                            Minikel clinical T-I universe              ALL
#> 14                             Measured proteins background              ALL
#> 15       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 16                             Measured proteins background              ALL
#> 17                             Measured proteins background              ALL
#> 18       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 19                            Minikel clinical T-I universe              ALL
#> 20                             Measured proteins background              ALL
#> 21       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 22                            Minikel clinical T-I universe              ALL
#> 23                            Minikel clinical T-I universe              ALL
#> 24                             Measured proteins background       hematology
#> 25       UNIVERSE 2: Phase-I-entered + ANY genetic evidence       congenital
#> 26                             Measured proteins background              ALL
#> 27                            Minikel clinical T-I universe              ALL
#> 28  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)        neurology
#> 29                             Measured proteins background              ALL
#> 30                             Measured proteins background              ALL
#> 31  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 32                            Minikel clinical T-I universe              ALL
#> 33                             Measured proteins background              ALL
#> 34                            Minikel clinical T-I universe              ALL
#> 35                            Minikel clinical T-I universe              ALL
#> 36                             Measured proteins background              ALL
#> 37                            Minikel clinical T-I universe              ALL
#> 38                             Measured proteins background      dermatology
#> 39  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 40  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 41                             Measured proteins background              ALL
#> 42  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 43                             Measured proteins background        metabolic
#> 44                            Minikel clinical T-I universe              ALL
#> 45       UNIVERSE 2: Phase-I-entered + ANY genetic evidence       hematology
#> 46                            Minikel clinical T-I universe              ALL
#> 47       UNIVERSE 2: Phase-I-entered + ANY genetic evidence  musculoskeletal
#> 48                             Measured proteins background              ALL
#> 49       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 50                             Measured proteins background              ALL
#> 51  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 52                             Measured proteins background              ALL
#> 53                            Minikel clinical T-I universe              ALL
#> 54                             Measured proteins background              ALL
#> 55  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 56                            Minikel clinical T-I universe              ALL
#> 57       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 58       UNIVERSE 2: Phase-I-entered + ANY genetic evidence         oncology
#> 59                             Measured proteins background              ALL
#> 60       UNIVERSE 2: Phase-I-entered + ANY genetic evidence        neurology
#> 61  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 62                             Measured proteins background              ALL
#> 63                            Minikel clinical T-I universe              ALL
#> 64                            Minikel clinical T-I universe              ALL
#> 65                             Measured proteins background              ALL
#> 66                            Minikel clinical T-I universe              ALL
#> 67                             Measured proteins background              ALL
#> 68       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 69                             Measured proteins background              ALL
#> 70  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 71  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)        digestive
#> 72                            Minikel clinical T-I universe              ALL
#> 73                            Minikel clinical T-I universe              ALL
#> 74                            Minikel clinical T-I universe              ALL
#> 75  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)      dermatology
#> 76                             Measured proteins background              ALL
#> 77  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)   signs/symptoms
#> 78                            Minikel clinical T-I universe              ALL
#> 79                             Measured proteins background              ALL
#> 80       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 81  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)  musculoskeletal
#> 82                             Measured proteins background              ALL
#> 83                             Measured proteins background              ALL
#> 84                            Minikel clinical T-I universe              ALL
#> 85                            Minikel clinical T-I universe              ALL
#> 86                            Minikel clinical T-I universe              ALL
#> 87                             Measured proteins background              ALL
#> 88                            Minikel clinical T-I universe              ALL
#> 89                            Minikel clinical T-I universe              ALL
#> 90                        Full Minikel T-I pairs background              ALL
#> 91                             Measured proteins background              ALL
#> 92                             Measured proteins background  musculoskeletal
#> 93                             Measured proteins background              ALL
#> 94                             Measured proteins background        digestive
#> 95                             Measured proteins background              ALL
#> 96       UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 97                            Minikel clinical T-I universe              ALL
#> 98  UNIVERSE 1: All Phase-I-entered TIs (measured proteins)       hematology
#> 99                             Measured proteins background       congenital
#> 100                           Minikel clinical T-I universe              ALL
#> 101 UNIVERSE 1: All Phase-I-entered TIs (measured proteins)         oncology
#> 102      UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 103                           Minikel clinical T-I universe              ALL
#> 104                            Measured proteins background              ALL
#> 105 UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 106      UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 107                           Minikel clinical T-I universe              ALL
#> 108      UNIVERSE 2: Phase-I-entered + ANY genetic evidence   signs/symptoms
#> 109                            Measured proteins background              ALL
#> 110      UNIVERSE 2: Phase-I-entered + ANY genetic evidence              ALL
#> 111 UNIVERSE 1: All Phase-I-entered TIs (measured proteins)              ALL
#> 112                            Measured proteins background              ALL
#> 113                            Measured proteins background              ALL
#> 114                            Measured proteins background              ALL
#> 115      UNIVERSE 2: Phase-I-entered + ANY genetic evidence        metabolic
#> 116                            Measured proteins background      respiratory
#> 117 UNIVERSE 1: All Phase-I-entered TIs (measured proteins)       congenital
#> 118      UNIVERSE 2: Phase-I-entered + ANY genetic evidence   cardiovascular
#> 119                           Minikel clinical T-I universe              ALL
#> 120                            Measured proteins background   cardiovascular
#> 121                           Minikel clinical T-I universe              ALL
#> 122      UNIVERSE 2: Phase-I-entered + ANY genetic evidence        digestive
#> 123                            Measured proteins background              ALL
#> 124                            Measured proteins background              ALL
#> 125                           Minikel clinical T-I universe              ALL
#> 126      UNIVERSE 2: Phase-I-entered + ANY genetic evidence      dermatology
#> 127                            Measured proteins background              ALL
#> 128                            Measured proteins background              ALL
#> 129                            Measured proteins background              ALL
#> 130                            Measured proteins background              ALL
#> 131                           Minikel clinical T-I universe              ALL
#> 132                            Measured proteins background              ALL
#>                                       support_definition
#> 1                                  pQTL + L2G share ≥0.5
#> 2                                               L2G only
#> 3                                  pQTL + L2G share ≥0.5
#> 4                          By pQTL MR-coloc type: Cis-MR
#> 5                  By L2G share only: L2G share: >= 0.25
#> 6                                             L2G + pQTL
#> 7                                  pQTL + L2G share ≥0.5
#> 8                                  pQTL + L2G share ≥0.5
#> 9                                  pQTL + L2G share ≥0.5
#> 10                                 pQTL + L2G share ≥0.5
#> 11               By pQTL + L2G share: L2G share: >= 0.25
#> 12                                 pQTL + L2G share ≥0.5
#> 13                   By genetic evidence source: FinnGen
#> 14               By pQTL + L2G share: L2G share: >= 0.25
#> 15                                 pQTL + L2G share ≥0.5
#> 16                       By pQTL MR-coloc type: MR+coloc
#> 17                      By genetic evidence source: pQTL
#> 18                                 pQTL + L2G share ≥0.5
#> 19    By genetic evidence source: Genebass (gene burden)
#> 20                       By pQTL MR-coloc type: Mixed-MR
#> 21                                 pQTL + L2G share ≥0.5
#> 22                  By L2G share only: L2G share: >= 0.5
#> 23                   By genetic evidence source: FinnGen
#> 24                                 pQTL + L2G share ≥0.5
#> 25                                 pQTL + L2G share ≥0.5
#> 26                                            L2G + pQTL
#> 27              By genetic evidence source: GWAS catalog
#> 28                                 pQTL + L2G share ≥0.5
#> 29                                 pQTL + L2G share ≥0.5
#> 30                                 pQTL + L2G share ≥0.5
#> 31                                 pQTL + L2G share ≥0.5
#> 32                  By genetic evidence source: Genebass
#> 33                By pQTL + L2G share: L2G share: >= 0.5
#> 34                                              L2G only
#> 35                                              L2G only
#> 36                                            L2G + pQTL
#> 37                  By genetic evidence source: Genebass
#> 38                                 pQTL + L2G share ≥0.5
#> 39                                 pQTL + L2G share ≥0.5
#> 40                                 pQTL + L2G share ≥0.5
#> 41                                            L2G + pQTL
#> 42                                 pQTL + L2G share ≥0.5
#> 43                                 pQTL + L2G share ≥0.5
#> 44                 By L2G share only: L2G share: >= 0.75
#> 45                                 pQTL + L2G share ≥0.5
#> 46                      By genetic evidence source: OMIM
#> 47                                 pQTL + L2G share ≥0.5
#> 48                      By genetic evidence source: pQTL
#> 49                                 pQTL + L2G share ≥0.5
#> 50               By pQTL + L2G share: L2G share: >= 0.75
#> 51                                 pQTL + L2G share ≥0.5
#> 52                                            L2G + pQTL
#> 53                                              L2G only
#> 54                                 pQTL + L2G share ≥0.5
#> 55                                 pQTL + L2G share ≥0.5
#> 56  By genetic evidence source: OMIM (Mendelian disease)
#> 57                                 pQTL + L2G share ≥0.5
#> 58                                 pQTL + L2G share ≥0.5
#> 59                       By pQTL MR-coloc type: Trans-MR
#> 60                                 pQTL + L2G share ≥0.5
#> 61                                 pQTL + L2G share ≥0.5
#> 62                       By pQTL MR-coloc type: Mixed-MR
#> 63                                              L2G only
#> 64                   By genetic evidence source: FinnGen
#> 65                      By genetic evidence source: pQTL
#> 66                   By genetic evidence source: All OTG
#> 67                         By pQTL MR-coloc type: Cis-MR
#> 68                                 pQTL + L2G share ≥0.5
#> 69                       By pQTL MR-coloc type: Mixed-MR
#> 70                                 pQTL + L2G share ≥0.5
#> 71                                 pQTL + L2G share ≥0.5
#> 72                                              L2G only
#> 73                  By L2G share only: L2G share: >= 0.5
#> 74                      By genetic evidence source: OMIM
#> 75                                 pQTL + L2G share ≥0.5
#> 76                By pQTL + L2G share: L2G share: >= 0.5
#> 77                                 pQTL + L2G share ≥0.5
#> 78                   By genetic evidence source: All OTG
#> 79                      By protein platform: pQTL: Olink
#> 80                                 pQTL + L2G share ≥0.5
#> 81                                 pQTL + L2G share ≥0.5
#> 82                                 pQTL + L2G share ≥0.5
#> 83                                            L2G + pQTL
#> 84                  By L2G share only: L2G share: >= 0.5
#> 85                   By genetic evidence source: All OTG
#> 86                 By L2G share only: L2G share: >= 0.75
#> 87                                 pQTL + L2G share ≥0.5
#> 88                 By L2G share only: L2G share: >= 0.75
#> 89                 By L2G share only: L2G share: >= 0.25
#> 90                                 pQTL + L2G share ≥0.5
#> 91               By pQTL + L2G share: L2G share: >= 0.25
#> 92                                 pQTL + L2G share ≥0.5
#> 93                       By pQTL MR-coloc type: Trans-MR
#> 94                                 pQTL + L2G share ≥0.5
#> 95                                            L2G + pQTL
#> 96                                 pQTL + L2G share ≥0.5
#> 97                                              L2G only
#> 98                                 pQTL + L2G share ≥0.5
#> 99                                 pQTL + L2G share ≥0.5
#> 100                  By genetic evidence source: PICCOLO
#> 101                                pQTL + L2G share ≥0.5
#> 102                                pQTL + L2G share ≥0.5
#> 103                                             L2G only
#> 104              By pQTL + L2G share: L2G share: >= 0.75
#> 105                                pQTL + L2G share ≥0.5
#> 106                                pQTL + L2G share ≥0.5
#> 107             By genetic evidence source: GWAS catalog
#> 108                                pQTL + L2G share ≥0.5
#> 109                                pQTL + L2G share ≥0.5
#> 110                                pQTL + L2G share ≥0.5
#> 111                                pQTL + L2G share ≥0.5
#> 112                      By pQTL MR-coloc type: MR+coloc
#> 113                                           L2G + pQTL
#> 114               By pQTL + L2G share: L2G share: >= 0.5
#> 115                                pQTL + L2G share ≥0.5
#> 116                                pQTL + L2G share ≥0.5
#> 117                                pQTL + L2G share ≥0.5
#> 118                                pQTL + L2G share ≥0.5
#> 119                                             L2G only
#> 120                                pQTL + L2G share ≥0.5
#> 121             By genetic evidence source: GWAS catalog
#> 122                                pQTL + L2G share ≥0.5
#> 123                                pQTL + L2G share ≥0.5
#> 124                  By protein platform: pQTL: Somascan
#> 125               By genetic evidence source: Neale UKBB
#> 126                                pQTL + L2G share ≥0.5
#> 127              By pQTL + L2G share: L2G share: >= 0.75
#> 128                      By pQTL MR-coloc type: MR+coloc
#> 129                      By pQTL MR-coloc type: Trans-MR
#> 130                                           L2G + pQTL
#> 131                By L2G share only: L2G share: >= 0.25
#> 132                        By pQTL MR-coloc type: Cis-MR
#>      genetic_evidence_source l2g_threshold mr_coloc_type proteomic_platform
#> 1                       pQTL          0.50          <NA>               <NA>
#> 2                   L2G only          0.50          <NA>               <NA>
#> 3                       pQTL          0.50          <NA>               <NA>
#> 4                     Cis-MR            NA        Cis-MR               <NA>
#> 5         L2G share: >= 0.25          0.25          <NA>               <NA>
#> 6                 L2G + pQTL          0.50          <NA>               <NA>
#> 7                       pQTL          0.50          <NA>               <NA>
#> 8                       pQTL          0.50          <NA>               <NA>
#> 9                       pQTL          0.50          <NA>               <NA>
#> 10                      pQTL          0.50          <NA>               <NA>
#> 11        L2G share: >= 0.25          0.25          <NA>               <NA>
#> 12                      pQTL          0.50          <NA>               <NA>
#> 13                   FinnGen            NA          <NA>               <NA>
#> 14        L2G share: >= 0.25          0.25          <NA>               <NA>
#> 15                      pQTL          0.50          <NA>               <NA>
#> 16                  MR+coloc            NA      MR+coloc               <NA>
#> 17                      pQTL            NA          <NA>               <NA>
#> 18                      pQTL          0.50          <NA>               <NA>
#> 19    Genebass (gene burden)            NA          <NA>               <NA>
#> 20                  Mixed-MR            NA      Mixed-MR               <NA>
#> 21                      pQTL          0.50          <NA>               <NA>
#> 22         L2G share: >= 0.5          0.50          <NA>               <NA>
#> 23                   FinnGen            NA          <NA>               <NA>
#> 24                      pQTL          0.50          <NA>               <NA>
#> 25                      pQTL          0.50          <NA>               <NA>
#> 26                L2G + pQTL          0.50          <NA>               <NA>
#> 27              GWAS catalog            NA          <NA>               <NA>
#> 28                      pQTL          0.50          <NA>               <NA>
#> 29                      pQTL          0.50          <NA>               <NA>
#> 30                      pQTL          0.50          <NA>               <NA>
#> 31                      pQTL          0.50          <NA>               <NA>
#> 32                  Genebass            NA          <NA>               <NA>
#> 33         L2G share: >= 0.5          0.50          <NA>               <NA>
#> 34                  L2G only          0.50          <NA>               <NA>
#> 35                  L2G only          0.50          <NA>               <NA>
#> 36                L2G + pQTL          0.50          <NA>               <NA>
#> 37                  Genebass            NA          <NA>               <NA>
#> 38                      pQTL          0.50          <NA>               <NA>
#> 39                      pQTL          0.50          <NA>               <NA>
#> 40                      pQTL          0.50          <NA>               <NA>
#> 41                L2G + pQTL          0.50          <NA>               <NA>
#> 42                      pQTL          0.50          <NA>               <NA>
#> 43                      pQTL          0.50          <NA>               <NA>
#> 44        L2G share: >= 0.75          0.75          <NA>               <NA>
#> 45                      pQTL          0.50          <NA>               <NA>
#> 46                      OMIM            NA          <NA>               <NA>
#> 47                      pQTL          0.50          <NA>               <NA>
#> 48                      pQTL            NA          <NA>               <NA>
#> 49                      pQTL          0.50          <NA>               <NA>
#> 50        L2G share: >= 0.75          0.75          <NA>               <NA>
#> 51                      pQTL          0.50          <NA>               <NA>
#> 52                L2G + pQTL          0.50          <NA>               <NA>
#> 53                  L2G only          0.50          <NA>               <NA>
#> 54                      pQTL          0.50          <NA>               <NA>
#> 55                      pQTL          0.50          <NA>               <NA>
#> 56  OMIM (Mendelian disease)            NA          <NA>               <NA>
#> 57                      pQTL          0.50          <NA>               <NA>
#> 58                      pQTL          0.50          <NA>               <NA>
#> 59                  Trans-MR            NA      Trans-MR               <NA>
#> 60                      pQTL          0.50          <NA>               <NA>
#> 61                      pQTL          0.50          <NA>               <NA>
#> 62                  Mixed-MR            NA      Mixed-MR               <NA>
#> 63                  L2G only          0.50          <NA>               <NA>
#> 64                   FinnGen            NA          <NA>               <NA>
#> 65                      pQTL            NA          <NA>               <NA>
#> 66                   All OTG            NA          <NA>               <NA>
#> 67                    Cis-MR            NA        Cis-MR               <NA>
#> 68                      pQTL          0.50          <NA>               <NA>
#> 69                  Mixed-MR            NA      Mixed-MR               <NA>
#> 70                      pQTL          0.50          <NA>               <NA>
#> 71                      pQTL          0.50          <NA>               <NA>
#> 72                  L2G only          0.50          <NA>               <NA>
#> 73         L2G share: >= 0.5          0.50          <NA>               <NA>
#> 74                      OMIM            NA          <NA>               <NA>
#> 75                      pQTL          0.50          <NA>               <NA>
#> 76         L2G share: >= 0.5          0.50          <NA>               <NA>
#> 77                      pQTL          0.50          <NA>               <NA>
#> 78                   All OTG            NA          <NA>               <NA>
#> 79               pQTL: Olink            NA          <NA>              Olink
#> 80                      pQTL          0.50          <NA>               <NA>
#> 81                      pQTL          0.50          <NA>               <NA>
#> 82                      pQTL          0.50          <NA>               <NA>
#> 83                L2G + pQTL          0.50          <NA>               <NA>
#> 84         L2G share: >= 0.5          0.50          <NA>               <NA>
#> 85                   All OTG            NA          <NA>               <NA>
#> 86        L2G share: >= 0.75          0.75          <NA>               <NA>
#> 87                      pQTL          0.50          <NA>               <NA>
#> 88        L2G share: >= 0.75          0.75          <NA>               <NA>
#> 89        L2G share: >= 0.25          0.25          <NA>               <NA>
#> 90                      pQTL          0.50          <NA>               <NA>
#> 91        L2G share: >= 0.25          0.25          <NA>               <NA>
#> 92                      pQTL          0.50          <NA>               <NA>
#> 93                  Trans-MR            NA      Trans-MR               <NA>
#> 94                      pQTL          0.50          <NA>               <NA>
#> 95                L2G + pQTL          0.50          <NA>               <NA>
#> 96                      pQTL          0.50          <NA>               <NA>
#> 97                  L2G only          0.50          <NA>               <NA>
#> 98                      pQTL          0.50          <NA>               <NA>
#> 99                      pQTL          0.50          <NA>               <NA>
#> 100                  PICCOLO            NA          <NA>               <NA>
#> 101                     pQTL          0.50          <NA>               <NA>
#> 102                     pQTL          0.50          <NA>               <NA>
#> 103                 L2G only          0.50          <NA>               <NA>
#> 104       L2G share: >= 0.75          0.75          <NA>               <NA>
#> 105                     pQTL          0.50          <NA>               <NA>
#> 106                     pQTL          0.50          <NA>               <NA>
#> 107             GWAS catalog            NA          <NA>               <NA>
#> 108                     pQTL          0.50          <NA>               <NA>
#> 109                     pQTL          0.50          <NA>               <NA>
#> 110                     pQTL          0.50          <NA>               <NA>
#> 111                     pQTL          0.50          <NA>               <NA>
#> 112                 MR+coloc            NA      MR+coloc               <NA>
#> 113               L2G + pQTL          0.50          <NA>               <NA>
#> 114        L2G share: >= 0.5          0.50          <NA>               <NA>
#> 115                     pQTL          0.50          <NA>               <NA>
#> 116                     pQTL          0.50          <NA>               <NA>
#> 117                     pQTL          0.50          <NA>               <NA>
#> 118                     pQTL          0.50          <NA>               <NA>
#> 119                 L2G only          0.50          <NA>               <NA>
#> 120                     pQTL          0.50          <NA>               <NA>
#> 121             GWAS catalog            NA          <NA>               <NA>
#> 122                     pQTL          0.50          <NA>               <NA>
#> 123                     pQTL          0.50          <NA>               <NA>
#> 124           pQTL: Somascan            NA          <NA>           Somascan
#> 125               Neale UKBB            NA          <NA>               <NA>
#> 126                     pQTL          0.50          <NA>               <NA>
#> 127       L2G share: >= 0.75          0.75          <NA>               <NA>
#> 128                 MR+coloc            NA      MR+coloc               <NA>
#> 129                 Trans-MR            NA      Trans-MR               <NA>
#> 130               L2G + pQTL          0.50          <NA>               <NA>
#> 131       L2G share: >= 0.25          0.25          <NA>               <NA>
#> 132                   Cis-MR            NA        Cis-MR               <NA>
#>          protein_family leave_one_out_area supported_start_n
#> 1                  <NA>         hematology                37
#> 2   catalytic_receptors               <NA>               723
#> 3                  <NA>    musculoskeletal                48
#> 4                  <NA>               <NA>                43
#> 5                  <NA>               <NA>               608
#> 6          ion_channels               <NA>                 0
#> 7                  <NA>               <NA>                 6
#> 8                  <NA>     cardiovascular                41
#> 9                  <NA>               <NA>                 2
#> 10                 <NA>               <NA>                 8
#> 11                 <NA>               <NA>                64
#> 12                 <NA>               <NA>                 2
#> 13                 <NA>               <NA>                79
#> 14                 <NA>               <NA>                61
#> 15                 <NA>          metabolic                43
#> 16                 <NA>               <NA>                39
#> 17                 <NA>               <NA>                49
#> 18                 <NA>          digestive                38
#> 19                 <NA>               <NA>                46
#> 20                 <NA>               <NA>                27
#> 21                 <NA>     signs/symptoms                47
#> 22                 <NA>               <NA>               484
#> 23                 <NA>               <NA>                79
#> 24                 <NA>               <NA>                12
#> 25                 <NA>               <NA>                 3
#> 26         transporters               <NA>                 0
#> 27                 <NA>               <NA>               455
#> 28                 <NA>               <NA>                 2
#> 29                 <NA>               <NA>                40
#> 30                 <NA>               <NA>                78
#> 31                 <NA>     cardiovascular                41
#> 32                 <NA>               <NA>                46
#> 33                 <NA>               <NA>                46
#> 34         sm_tractable               <NA>              3244
#> 35         transporters               <NA>               127
#> 36          rhodop_gpcr               <NA>                 0
#> 37                 <NA>               <NA>                46
#> 38                 <NA>               <NA>                 1
#> 39                 <NA>        dermatology                48
#> 40                 <NA>          neurology                47
#> 41              kinases               <NA>                 4
#> 42                 <NA>          metabolic                43
#> 43                 <NA>               <NA>                 6
#> 44                 <NA>               <NA>               297
#> 45                 <NA>               <NA>                12
#> 46                 <NA>               <NA>               192
#> 47                 <NA>               <NA>                 1
#> 48                 <NA>               <NA>                46
#> 49                 <NA>        dermatology                48
#> 50                 <NA>               <NA>                30
#> 51                 <NA>   (none - overall)                49
#> 52              enzymes               <NA>                 9
#> 53              kinases               <NA>               463
#> 54                 <NA>               <NA>                49
#> 55                 <NA>           oncology                48
#> 56                 <NA>               <NA>               192
#> 57                 <NA>    musculoskeletal                48
#> 58                 <NA>               <NA>                 1
#> 59                 <NA>               <NA>                21
#> 60                 <NA>               <NA>                 2
#> 61                 <NA>         congenital                46
#> 62                 <NA>               <NA>                24
#> 63    nuclear_receptors               <NA>               150
#> 64                 <NA>               <NA>                79
#> 65                 <NA>               <NA>                49
#> 66                 <NA>               <NA>               484
#> 67                 <NA>               <NA>                40
#> 68                 <NA>        respiratory                47
#> 69                 <NA>               <NA>                27
#> 70                 <NA>          digestive                38
#> 71                 <NA>               <NA>                11
#> 72          rhodop_gpcr               <NA>               579
#> 73                 <NA>               <NA>               484
#> 74                 <NA>               <NA>               192
#> 75                 <NA>               <NA>                 1
#> 76                 <NA>               <NA>                49
#> 77                 <NA>               <NA>                 2
#> 78                 <NA>               <NA>               484
#> 79                 <NA>               <NA>                42
#> 80                 <NA>          neurology                47
#> 81                 <NA>               <NA>                 1
#> 82                 <NA>               <NA>                78
#> 83         sm_tractable               <NA>                37
#> 84                 <NA>               <NA>               484
#> 85                 <NA>               <NA>               484
#> 86                 <NA>               <NA>               297
#> 87                 <NA>               <NA>                49
#> 88                 <NA>               <NA>               297
#> 89                 <NA>               <NA>               608
#> 90                 <NA>               <NA>                49
#> 91                 <NA>               <NA>                64
#> 92                 <NA>               <NA>                 1
#> 93                 <NA>               <NA>                23
#> 94                 <NA>               <NA>                11
#> 95    nuclear_receptors               <NA>                 0
#> 96                 <NA>   (none - overall)                49
#> 97              enzymes               <NA>               614
#> 98                 <NA>               <NA>                12
#> 99                 <NA>               <NA>                 3
#> 100                <NA>               <NA>               125
#> 101                <NA>               <NA>                 1
#> 102                <NA>         congenital                46
#> 103        ab_tractable               <NA>              3370
#> 104                <NA>               <NA>                33
#> 105                <NA>        respiratory                47
#> 106                <NA>           oncology                48
#> 107                <NA>               <NA>               455
#> 108                <NA>               <NA>                 2
#> 109                <NA>               <NA>                49
#> 110                <NA>         hematology                37
#> 111                <NA>     signs/symptoms                47
#> 112                <NA>               <NA>                39
#> 113        ab_tractable               <NA>                48
#> 114                <NA>               <NA>                49
#> 115                <NA>               <NA>                 6
#> 116                <NA>               <NA>                 2
#> 117                <NA>               <NA>                 3
#> 118                <NA>               <NA>                 8
#> 119        ion_channels               <NA>               193
#> 120                <NA>               <NA>                 8
#> 121                <NA>               <NA>               455
#> 122                <NA>               <NA>                11
#> 123                <NA>               <NA>                26
#> 124                <NA>               <NA>                16
#> 125                <NA>               <NA>               110
#> 126                <NA>               <NA>                 1
#> 127                <NA>               <NA>                33
#> 128                <NA>               <NA>                36
#> 129                <NA>               <NA>                23
#> 130 catalytic_receptors               <NA>                16
#> 131                <NA>               <NA>               608
#> 132                <NA>               <NA>                43
#>     supported_success_n unsupported_start_n unsupported_success_n pos_supported
#> 1                    14                6127                   617     0.3783784
#> 2                   131                1562                   218     0.1811895
#> 3                    22                6097                   634     0.4583333
#> 4                    20                7172                   761     0.4651163
#> 5                   147               12414                  1372     0.2417763
#> 6                     0                  78                    23            NA
#> 7                     2                 145                    13     0.3333333
#> 8                    20                 278                    63     0.4878049
#> 9                     1                  27                     1     0.5000000
#> 10                    3                 271                    44     0.3750000
#> 11                   25                7149                   755     0.3906250
#> 12                    1                 219                    21     0.5000000
#> 13                   26               12943                  1493     0.3291139
#> 14                   25                7139                   755     0.4098361
#> 15                   21                 269                    64     0.4883721
#> 16                   20                7174                   760     0.5128205
#> 17                   23                7164                   757     0.4693878
#> 18                   19                 278                    70     0.5000000
#> 19                   14               12976                  1505     0.3043478
#> 20                   14                7188                   767     0.5185185
#> 21                   23                 295                    69     0.4893617
#> 22                  127               12538                  1392     0.2623967
#> 23                   26               12943                  1493     0.3291139
#> 24                    9                 236                    56     0.7500000
#> 25                    2                  20                     8     0.6666667
#> 26                    0                  23                     3            NA
#> 27                  124               12567                  1395     0.2725275
#> 28                    0                 451                    52     0.0000000
#> 29                   33                3867                  1633     0.8250000
#> 30                   57               12051                  8103     0.7307692
#> 31                   20                6092                   629     0.4878049
#> 32                   14               12976                  1505     0.3043478
#> 33                   23                7154                   757     0.5000000
#> 34                  470                7785                   918     0.1448829
#> 35                   26                 164                    47     0.2047244
#> 36                    0                 115                    26            NA
#> 37                   14               12976                  1505     0.3043478
#> 38                    1                 302                    32     1.0000000
#> 39                   22                6061                   641     0.4583333
#> 40                   23                5912                   621     0.4893617
#> 41                    3                1292                   180     0.7500000
#> 42                   21                6218                   660     0.4883721
#> 43                    2                 145                    13     0.3333333
#> 44                   87               12725                  1432     0.2929293
#> 45                    9                  31                    18     0.7500000
#> 46                   79               12830                  1440     0.4114583
#> 47                    1                  33                     6     1.0000000
#> 48                   23                7154                   757     0.5000000
#> 49                   22                 280                    69     0.4583333
#> 50                   18                7170                   762     0.6000000
#> 51                   23                6363                   673     0.4693878
#> 52                    7                1383                   149     0.7777778
#> 53                   56                1440                   195     0.1209503
#> 54                   45                7164                  5788     0.9183673
#> 55                   23                2336                   296     0.4791667
#> 56                   79               12830                  1440     0.4114583
#> 57                   22                 266                    64     0.4583333
#> 58                    0                  51                    12     0.0000000
#> 59                   13                7179                   767     0.6190476
#> 60                    0                  42                    10     0.0000000
#> 61                   21                6268                   657     0.4565217
#> 62                   14                7176                   766     0.5833333
#> 63                   40                 175                    43     0.2666667
#> 64                   26               12943                  1493     0.3291139
#> 65                   23                7166                   758     0.4693878
#> 66                  127               12538                  1392     0.2623967
#> 67                   20                7160                   760     0.5000000
#> 68                   22                 272                    69     0.4680851
#> 69                   14                7186                   766     0.5185185
#> 70                   19                6079                   666     0.5000000
#> 71                    4                 284                     7     0.3636364
#> 72                  117                 809                    82     0.2020725
#> 73                  127               12538                  1392     0.2623967
#> 74                   79               12830                  1440     0.4114583
#> 75                    1                 302                    32     1.0000000
#> 76                   23                7166                   758     0.4693878
#> 77                    0                  67                    16     0.0000000
#> 78                  127               12538                  1392     0.2623967
#> 79                   20                3259                   403     0.4761905
#> 80                   23                 257                    60     0.4893617
#> 81                    1                 266                    39     1.0000000
#> 82                   23               12051                   757     0.2948718
#> 83                   19                5666                   658     0.5135135
#> 84                  127               12538                  1392     0.2623967
#> 85                  127               12538                  1392     0.2623967
#> 86                   87               12725                  1432     0.2929293
#> 87                   23                7164                   757     0.4693878
#> 88                   87               12725                  1432     0.2929293
#> 89                  147               12414                  1372     0.2417763
#> 90                   23               12973                  1496     0.4693878
#> 91                   25                7151                   756     0.3906250
#> 92                    1                 266                    39     1.0000000
#> 93                   13                7190                   767     0.5652174
#> 94                    4                 284                     7     0.3636364
#> 95                    0                  47                    13            NA
#> 96                   23                 299                    70     0.4693878
#> 97                   70                1938                   228     0.1140065
#> 98                    9                 236                    56     0.7500000
#> 99                    2                  95                    16     0.6666667
#> 100                  33               12897                  1486     0.2640000
#> 101                   0                4027                   377     0.0000000
#> 102                  21                 279                    62     0.4565217
#> 103                 463                7340                   880     0.1373887
#> 104                  18                7182                   763     0.5454545
#> 105                  22                6144                   652     0.4680851
#> 106                  23                 248                    58     0.4791667
#> 107                 124               12567                  1395     0.2725275
#> 108                   0                   4                     1     0.0000000
#> 109                  23                7164                   757     0.4693878
#> 110                  14                 268                    52     0.3783784
#> 111                  23                6296                   657     0.4893617
#> 112                  20                7176                   761     0.5128205
#> 113                  22                6326                   714     0.4583333
#> 114                  23                7164                   757     0.4693878
#> 115                   2                  30                     6     0.3333333
#> 116                   1                 219                    21     0.5000000
#> 117                   2                  95                    16     0.6666667
#> 118                   3                  21                     7     0.3750000
#> 119                  26                 369                    69     0.1347150
#> 120                   3                 271                    44     0.3750000
#> 121                 124               12567                  1395     0.2725275
#> 122                   4                  21                     0     0.3636364
#> 123                  23                1109                   757     0.8846154
#> 124                   6                 843                    91     0.3750000
#> 125                  40               12912                  1479     0.3636364
#> 126                   1                  19                     1     1.0000000
#> 127                  18                7180                   762     0.5454545
#> 128                  20                7164                   760     0.5555556
#> 129                  13                7192                   768     0.5652174
#> 130                   7                1876                   277     0.4375000
#> 131                 147               12414                  1372     0.2417763
#> 132                  20                7170                   760     0.4651163
#>     pos_unsupported relative_success rs_ci_lower rs_ci_upper rs_p
#> 1        0.10070181        3.7574138  2.46948557    5.717044   NA
#> 2        0.13956466        1.2982476  1.06512676    1.582391   NA
#> 3        0.10398557        4.4076630  3.21266370    6.047160   NA
#> 4        0.10610708        4.3834612  3.15929763    6.081963   NA
#> 5        0.11052038        2.1900000  1.88000000    2.540000   NA
#> 6        0.29487179               NA  0.00000000          NA   NA
#> 7        0.08965517        3.7179487  1.07077947   12.909421   NA
#> 8        0.22661871        2.1525358  1.46984150    3.152320   NA
#> 9        0.03703704       13.5000000  1.26118825  144.506579   NA
#> 10       0.16236162        2.3096591  0.90712290    5.880708   NA
#> 11       0.10560918        3.6987790  2.70379386    5.059915   NA
#> 12       0.09589041        5.2142857  1.23006021   22.103613   NA
#> 13       0.11535193        2.8531289  2.07504927    3.922965   NA
#> 14       0.10575711        3.8800000  2.85000000    5.280000   NA
#> 15       0.23791822        2.0526890  1.41322983    2.981491   NA
#> 16       0.10593811        4.8407557  3.53910088    6.621150   NA
#> 17       0.10566723        4.4421319  3.27366856    6.027652   NA
#> 18       0.25179856        1.9857143  1.36199396    2.895065   NA
#> 19       0.11598335        2.6200000  1.69000000    4.070000   NA
#> 20       0.10670562        4.8593365  3.35792840    7.032059   NA
#> 21       0.23389831        2.0921986  1.46306121    2.991874   NA
#> 22       0.11102249        2.3634553  2.01931540    2.766245   NA
#> 23       0.11535193        2.8531289  2.07504927    3.922965   NA
#> 24       0.23728814        3.1607143  2.12127171    4.709493   NA
#> 25       0.40000000        1.6666667  0.63591847    4.368135   NA
#> 26       0.13043478               NA  0.00000000          NA   NA
#> 27       0.11100501        2.4550916  2.09614149    2.875509   NA
#> 28       0.11529933        1.4349206  0.11282239   18.249899   NA
#> 29       0.42229118        1.9536283  1.68586040    2.263926   NA
#> 30       0.67239233        1.0868197  0.94930871    1.244250   NA
#> 31       0.10325016        4.7244949  3.42292167    6.520994   NA
#> 32       0.11598335        2.6240647  1.69088441    4.072257   NA
#> 33       0.10581493        4.7300000  3.51000000    6.360000   NA
#> 34       0.11791908        1.2286635  1.10802756    1.362434   NA
#> 35       0.28658537        0.7143575  0.46969621    1.086461   NA
#> 36       0.22608696               NA  0.00000000          NA   NA
#> 37       0.11598335        2.6240647  1.69088441    4.072257   NA
#> 38       0.10596026        9.4375000  6.80110682   13.095869   NA
#> 39       0.10575813        4.3337884  3.15916708    5.945150   NA
#> 40       0.10504060        4.6587864  3.44659422    6.297315   NA
#> 41       0.13931889        5.3833333  3.00870288    9.632150   NA
#> 42       0.10614345        4.6010571  3.36010631    6.300314   NA
#> 43       0.08965517        3.7179487  1.07077947   12.909421   NA
#> 44       0.11253438        2.6000000  2.17000000    3.130000   NA
#> 45       0.58064516        1.2916667  0.82943103    2.011503   NA
#> 46       0.11223694        3.6659795  3.07426259    4.371587   NA
#> 47       0.18181818        5.5000000  2.66707782   11.342001   NA
#> 48       0.10581493        4.7300000  3.51000000    6.360000   NA
#> 49       0.24642857        1.8599034  1.28533303    2.691319   NA
#> 50       0.10627615        5.6500000  4.18000000    7.620000   NA
#> 51       0.10576772        4.4379113  3.26753231    6.027502   NA
#> 52       0.10773680        7.2192394  4.93335839   10.564288   NA
#> 53       0.13541667        0.8931716  0.67633680    1.179524   NA
#> 54       0.80792853        1.1366938  1.04486267    1.236596   NA
#> 55       0.12671233        3.7815315  2.76368273    5.174248   NA
#> 56       0.11223694        3.6700000  3.07000000    4.370000   NA
#> 57       0.24060150        1.9049479  1.31005840    2.769973   NA
#> 58       0.23529412        1.0400000  0.08987127   12.034992   NA
#> 59       0.10683939        5.7900000  4.12000000    8.160000   NA
#> 60       0.23809524        0.6825397  0.05149345    9.046985   NA
#> 61       0.10481812        4.3553703  3.15160537    6.018917   NA
#> 62       0.10674470        5.4600000  3.87000000    7.710000   NA
#> 63       0.24571429        1.0852713  0.74871258    1.573119   NA
#> 64       0.11535193        2.8500000  2.08000000    3.920000   NA
#> 65       0.10577728        4.4375101  3.27029751    6.021316   NA
#> 66       0.11102249        2.3634553  2.01931540    2.766245   NA
#> 67       0.10614525        4.7100000  3.43000000    6.470000   NA
#> 68       0.25367647        1.8452051  1.27882916    2.662421   NA
#> 69       0.10659616        4.8643265  3.36134753    7.039341   NA
#> 70       0.10955749        4.5638138  3.29443181    6.322303   NA
#> 71       0.02464789       14.7532468  5.05695704   43.041356   NA
#> 72       0.10135970        1.9936181  1.53512866    2.589042   NA
#> 73       0.11102249        2.3634553  2.01931540    2.766245   NA
#> 74       0.11223694        3.6659795  3.07426259    4.371587   NA
#> 75       0.10596026        9.4375000  6.80110682   13.095869   NA
#> 76       0.10577728        4.4375101  3.27029751    6.021316   NA
#> 77       0.23880597        0.6868687  0.05283822    8.928927   NA
#> 78       0.11102249        2.3600000  2.02000000    2.770000   NA
#> 79       0.12365756        3.8500000  2.77000000    5.360000   NA
#> 80       0.23346304        2.0960993  1.45284176    3.024164   NA
#> 81       0.14661654        6.8205128  5.10391643    9.114451   NA
#> 82       0.06281636        4.6941876  3.30781384    6.661619   NA
#> 83       0.11613131        4.4218352  3.20531778    6.100059   NA
#> 84       0.11102249        2.3600000  2.02000000    2.770000   NA
#> 85       0.11102249        2.3634553  2.01931540    2.766245   NA
#> 86       0.11253438        2.6030204  2.16704868    3.126702   NA
#> 87       0.10566723        4.4421319  3.27366856    6.027652   NA
#> 88       0.11253438        2.6030204  2.16704868    3.126702   NA
#> 89       0.11052038        2.1876175  1.88412906    2.539991   NA
#> 90       0.11531643        4.0704327  3.01096945    5.502687   NA
#> 91       0.10571948        3.6949198  2.70100118    5.054582   NA
#> 92       0.14661654        6.8205128  5.10391643    9.114451   NA
#> 93       0.10667594        5.2984525  3.67954937    7.629630   NA
#> 94       0.02464789       14.7532468  5.05695704   43.041356   NA
#> 95       0.27659574               NA  0.00000000          NA   NA
#> 96       0.23411371        2.0049563  1.39677015    2.877961   NA
#> 97       0.11764706        0.9690554  0.75321731    1.246743   NA
#> 98       0.23728814        3.1607143  2.12127171    4.709493   NA
#> 99       0.16842105        3.9583333  1.58306624    9.897503   NA
#> 100      0.11522059        2.2900000  1.70000000    3.080000   NA
#> 101      0.09361808        2.6675497  0.24142034   29.474820   NA
#> 102      0.22222222        2.0543478  1.39900588    3.016674   NA
#> 103      0.11989101        1.1459469  1.03185226    1.272657   NA
#> 104      0.10623782        5.1342786  3.73347242    7.060670   NA
#> 105      0.10611979        4.4109124  3.22457214    6.033715   NA
#> 106      0.23387097        2.0488506  1.41362386    2.969523   NA
#> 107      0.11100501        2.4550916  2.09614149    2.875509   NA
#> 108      0.25000000        0.5555556  0.03172985    9.727179   NA
#> 109      0.10566723        4.4421319  3.27366856    6.027652   NA
#> 110      0.19402985        1.9501040  1.20706026    3.150551   NA
#> 111      0.10435197        4.6895301  3.47106329    6.335722   NA
#> 112      0.10604794        4.8357424  3.53547229    6.614224   NA
#> 113      0.11286753        4.0608077  2.96292420    5.565501   NA
#> 114      0.10566723        4.4421319  3.27366856    6.027652   NA
#> 115      0.20000000        1.6666667  0.43688526    6.358140   NA
#> 116      0.09589041        5.2142857  1.23006021   22.103613   NA
#> 117      0.16842105        3.9583333  1.58306624    9.897503   NA
#> 118      0.33333333        1.1250000  0.38208793    3.312392   NA
#> 119      0.18699187        0.7204325  0.47522580    1.092161   NA
#> 120      0.16236162        2.3096591  0.90712290    5.880708   NA
#> 121      0.11100501        2.4600000  2.10000000    2.880000   NA
#> 122      0.00000000       16.5000000  0.96806722  281.230472   NA
#> 123      0.68259693        1.2959557  1.12158358    1.497437   NA
#> 124      0.10794781        3.4700000  1.79000000    6.730000   NA
#> 125      0.11454461        3.1700000  2.47000000    4.080000   NA
#> 126      0.05263158       19.0000000  2.82003733  128.012490   NA
#> 127      0.10612813        5.1395848  3.73729307    7.068039   NA
#> 128      0.10608599        5.2400000  3.88000000    7.070000   NA
#> 129      0.10678532        5.2930254  3.67581260    7.621748   NA
#> 130      0.14765458        2.9629964  1.68213843    5.219159   NA
#> 131      0.11052038        2.1876175  1.88412906    2.539991   NA
#> 132      0.10599721        4.3880049  3.16254109    6.088328   NA
#>                    panel_group                 source_label
#> 1                         <NA>                   hematology
#> 2                     L2G only          catalytic_receptors
#> 3                         <NA>              musculoskeletal
#> 4        By pQTL MR-coloc type                       Cis-MR
#> 5            By L2G share only           L2G share: >= 0.25
#> 6                   L2G + pQTL                 ion_channels
#> 7                         <NA>                    metabolic
#> 8                         <NA>               cardiovascular
#> 9                         <NA>                  respiratory
#> 10                        <NA>               cardiovascular
#> 11         By pQTL + L2G share           L2G share: >= 0.25
#> 12                        <NA>                  respiratory
#> 13  By genetic evidence source                      FinnGen
#> 14         By pQTL + L2G share           L2G share: >= 0.25
#> 15                        <NA>                    metabolic
#> 16       By pQTL MR-coloc type                     MR+coloc
#> 17  By genetic evidence source                         pQTL
#> 18                        <NA>                    digestive
#> 19  By genetic evidence source       Genebass (gene burden)
#> 20       By pQTL MR-coloc type                     Mixed-MR
#> 21                        <NA>               signs/symptoms
#> 22           By L2G share only            L2G share: >= 0.5
#> 23  By genetic evidence source                      FinnGen
#> 24                        <NA>                   hematology
#> 25                        <NA>                   congenital
#> 26                  L2G + pQTL                 transporters
#> 27  By genetic evidence source                 GWAS catalog
#> 28                        <NA>                    neurology
#> 29                        <NA>                     II > III
#> 30                        <NA>              Preclinical > I
#> 31                        <NA>               cardiovascular
#> 32  By genetic evidence source                     Genebass
#> 33         By pQTL + L2G share            L2G share: >= 0.5
#> 34                    L2G only                 sm_tractable
#> 35                    L2G only                 transporters
#> 36                  L2G + pQTL                  rhodop_gpcr
#> 37  By genetic evidence source                     Genebass
#> 38                        <NA>                  dermatology
#> 39                        <NA>                  dermatology
#> 40                        <NA>                    neurology
#> 41                  L2G + pQTL                      kinases
#> 42                        <NA>                    metabolic
#> 43                        <NA>                    metabolic
#> 44           By L2G share only           L2G share: >= 0.75
#> 45                        <NA>                   hematology
#> 46  By genetic evidence source                         OMIM
#> 47                        <NA>              musculoskeletal
#> 48  By genetic evidence source                         pQTL
#> 49                        <NA>                  dermatology
#> 50         By pQTL + L2G share           L2G share: >= 0.75
#> 51                        <NA>             (none - overall)
#> 52                  L2G + pQTL                      enzymes
#> 53                    L2G only                      kinases
#> 54                        <NA>                       I > II
#> 55                        <NA>                     oncology
#> 56  By genetic evidence source     OMIM (Mendelian disease)
#> 57                        <NA>              musculoskeletal
#> 58                        <NA>                     oncology
#> 59       By pQTL MR-coloc type                     Trans-MR
#> 60                        <NA>                    neurology
#> 61                        <NA>                   congenital
#> 62       By pQTL MR-coloc type                     Mixed-MR
#> 63                    L2G only            nuclear_receptors
#> 64  By genetic evidence source                      FinnGen
#> 65  By genetic evidence source                         pQTL
#> 66  By genetic evidence source                      All OTG
#> 67       By pQTL MR-coloc type                       Cis-MR
#> 68                        <NA>                  respiratory
#> 69       By pQTL MR-coloc type                     Mixed-MR
#> 70                        <NA>                    digestive
#> 71                        <NA>                    digestive
#> 72                    L2G only                  rhodop_gpcr
#> 73           By L2G share only            L2G share: >= 0.5
#> 74  By genetic evidence source                         OMIM
#> 75                        <NA>                  dermatology
#> 76         By pQTL + L2G share            L2G share: >= 0.5
#> 77                        <NA>               signs/symptoms
#> 78  By genetic evidence source                      All OTG
#> 79         By protein platform                  pQTL: Olink
#> 80                        <NA>                    neurology
#> 81                        <NA>              musculoskeletal
#> 82                        <NA>         Preclinical > Launch
#> 83                  L2G + pQTL                 sm_tractable
#> 84           By L2G share only            L2G share: >= 0.5
#> 85  By genetic evidence source                      All OTG
#> 86           By L2G share only           L2G share: >= 0.75
#> 87                        <NA>     pQTL (measured proteins)
#> 88           By L2G share only           L2G share: >= 0.75
#> 89           By L2G share only           L2G share: >= 0.25
#> 90                        <NA> pQTL (all Minikel T-I pairs)
#> 91         By pQTL + L2G share           L2G share: >= 0.25
#> 92                        <NA>              musculoskeletal
#> 93       By pQTL MR-coloc type                     Trans-MR
#> 94                        <NA>                    digestive
#> 95                  L2G + pQTL            nuclear_receptors
#> 96                        <NA>             (none - overall)
#> 97                    L2G only                      enzymes
#> 98                        <NA>                   hematology
#> 99                        <NA>                   congenital
#> 100 By genetic evidence source                      PICCOLO
#> 101                       <NA>                     oncology
#> 102                       <NA>                   congenital
#> 103                   L2G only                 ab_tractable
#> 104        By pQTL + L2G share           L2G share: >= 0.75
#> 105                       <NA>                  respiratory
#> 106                       <NA>                     oncology
#> 107 By genetic evidence source                 GWAS catalog
#> 108                       <NA>               signs/symptoms
#> 109                       <NA>                   I > Launch
#> 110                       <NA>                   hematology
#> 111                       <NA>               signs/symptoms
#> 112      By pQTL MR-coloc type                     MR+coloc
#> 113                 L2G + pQTL                 ab_tractable
#> 114        By pQTL + L2G share            L2G share: >= 0.5
#> 115                       <NA>                    metabolic
#> 116                       <NA>                  respiratory
#> 117                       <NA>                   congenital
#> 118                       <NA>               cardiovascular
#> 119                   L2G only                 ion_channels
#> 120                       <NA>               cardiovascular
#> 121 By genetic evidence source                 GWAS catalog
#> 122                       <NA>                    digestive
#> 123                       <NA>                 III > Launch
#> 124        By protein platform               pQTL: Somascan
#> 125 By genetic evidence source                   Neale UKBB
#> 126                       <NA>                  dermatology
#> 127        By pQTL + L2G share           L2G share: >= 0.75
#> 128      By pQTL MR-coloc type                     MR+coloc
#> 129      By pQTL MR-coloc type                     Trans-MR
#> 130                 L2G + pQTL          catalytic_receptors
#> 131          By L2G share only           L2G share: >= 0.25
#> 132      By pQTL MR-coloc type                       Cis-MR
#>            count_string_raw
#> 1        (14/37)/(617/6127)
#> 2    (131/723) / (218/1562)
#> 3        (22/48)/(634/6097)
#> 4        (20/43)/(761/7172)
#> 5    (147/608)/(1372/12414)
#> 6           (0/0) / (23/78)
#> 7            (2/6)/(13/145)
#> 8          (20/41)/(63/278)
#> 9              (1/2)/(1/27)
#> 10           (3/8)/(44/271)
#> 11       (25/64)/(755/7149)
#> 12           (1/2)/(21/219)
#> 13     (26/79)/(1493/12943)
#> 14       (25/61)/(755/7139)
#> 15         (21/43)/(64/269)
#> 16       (20/39)/(760/7174)
#> 17       (23/49)/(757/7164)
#> 18         (19/38)/(70/278)
#> 19     (14/46)/(1505/12976)
#> 20       (14/27)/(767/7188)
#> 21         (23/47)/(69/295)
#> 22   (127/484)/(1392/12538)
#> 23     (26/79)/(1493/12943)
#> 24          (9/12)/(56/236)
#> 25             (2/3)/(8/20)
#> 26           (0/0) / (3/23)
#> 27   (124/455)/(1395/12567)
#> 28           (0/2)/(52/451)
#> 29      (33/40)/(1633/3867)
#> 30     (57/78)/(8103/12051)
#> 31       (20/41)/(629/6092)
#> 32     (14/46)/(1505/12976)
#> 33       (23/46)/(757/7154)
#> 34  (470/3244) / (918/7785)
#> 35      (26/127) / (47/164)
#> 36         (0/0) / (26/115)
#> 37     (14/46)/(1505/12976)
#> 38           (1/1)/(32/302)
#> 39       (22/48)/(641/6061)
#> 40       (23/47)/(621/5912)
#> 41       (3/4) / (180/1292)
#> 42       (21/43)/(660/6218)
#> 43           (2/6)/(13/145)
#> 44    (87/297)/(1432/12725)
#> 45           (9/12)/(18/31)
#> 46    (79/192)/(1440/12830)
#> 47             (1/1)/(6/33)
#> 48       (23/46)/(757/7154)
#> 49         (22/48)/(69/280)
#> 50       (18/30)/(762/7170)
#> 51       (23/49)/(673/6363)
#> 52       (7/9) / (149/1383)
#> 53    (56/463) / (195/1440)
#> 54      (45/49)/(5788/7164)
#> 55       (23/48)/(296/2336)
#> 56    (79/192)/(1440/12830)
#> 57         (22/48)/(64/266)
#> 58            (0/1)/(12/51)
#> 59       (13/21)/(767/7179)
#> 60            (0/2)/(10/42)
#> 61       (21/46)/(657/6268)
#> 62       (14/24)/(766/7176)
#> 63      (40/150) / (43/175)
#> 64     (26/79)/(1493/12943)
#> 65       (23/49)/(758/7166)
#> 66   (127/484)/(1392/12538)
#> 67       (20/40)/(760/7160)
#> 68         (22/47)/(69/272)
#> 69       (14/27)/(766/7186)
#> 70       (19/38)/(666/6079)
#> 71           (4/11)/(7/284)
#> 72     (117/579) / (82/809)
#> 73   (127/484)/(1392/12538)
#> 74    (79/192)/(1440/12830)
#> 75           (1/1)/(32/302)
#> 76       (23/49)/(758/7166)
#> 77            (0/2)/(16/67)
#> 78   (127/484)/(1392/12538)
#> 79       (20/42)/(403/3259)
#> 80         (23/47)/(60/257)
#> 81           (1/1)/(39/266)
#> 82      (23/78)/(757/12051)
#> 83     (19/37) / (658/5666)
#> 84   (127/484)/(1392/12538)
#> 85   (127/484)/(1392/12538)
#> 86    (87/297)/(1432/12725)
#> 87       (23/49)/(757/7164)
#> 88    (87/297)/(1432/12725)
#> 89   (147/608)/(1372/12414)
#> 90     (23/49)/(1496/12973)
#> 91       (25/64)/(756/7151)
#> 92           (1/1)/(39/266)
#> 93       (13/23)/(767/7190)
#> 94           (4/11)/(7/284)
#> 95          (0/0) / (13/47)
#> 96         (23/49)/(70/299)
#> 97    (70/614) / (228/1938)
#> 98          (9/12)/(56/236)
#> 99            (2/3)/(16/95)
#> 100   (33/125)/(1486/12897)
#> 101        (0/1)/(377/4027)
#> 102        (21/46)/(62/279)
#> 103 (463/3370) / (880/7340)
#> 104      (18/33)/(763/7182)
#> 105      (22/47)/(652/6144)
#> 106        (23/48)/(58/248)
#> 107  (124/455)/(1395/12567)
#> 108             (0/2)/(1/4)
#> 109      (23/49)/(757/7164)
#> 110        (14/37)/(52/268)
#> 111      (23/47)/(657/6296)
#> 112      (20/39)/(761/7176)
#> 113    (22/48) / (714/6326)
#> 114      (23/49)/(757/7164)
#> 115            (2/6)/(6/30)
#> 116          (1/2)/(21/219)
#> 117           (2/3)/(16/95)
#> 118            (3/8)/(7/21)
#> 119     (26/193) / (69/369)
#> 120          (3/8)/(44/271)
#> 121  (124/455)/(1395/12567)
#> 122           (4/11)/(0/21)
#> 123      (23/26)/(757/1109)
#> 124         (6/16)/(91/843)
#> 125   (40/110)/(1479/12912)
#> 126            (1/1)/(1/19)
#> 127      (18/33)/(762/7180)
#> 128      (20/36)/(760/7164)
#> 129      (13/23)/(768/7192)
#> 130     (7/16) / (277/1876)
#> 131  (147/608)/(1372/12414)
#> 132      (20/43)/(760/7170)
#> 
#> $inputs
#> $inputs$mr
#>   exposure_id outcome_id  build locus_id mr_id target_id indication_id  mr_p
#> 1          P1         D1 GRCh38       L1    M1        G1            UC 4e-10
#>   l2g_share l2g_version mesh_similarity measured source_row coloc_id
#> 1      0.67          v8            0.91     TRUE          1     <NA>
#> 
#> $inputs$coloc
#>   exposure_id outcome_id  build locus_id coloc_id   h4 source_row
#> 1          P1         D1 GRCh38       L1       K1 0.93          1
#> 
#> $inputs$links
#> NULL
#> 
#> 
```
