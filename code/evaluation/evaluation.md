# Evaluation report

Run file: `output.csv` - 500 rows for 500 requests.

Each case's evidence pack is rebuilt independently from the dataset (no LLM) and the agent's row is checked for evidence (cited ids exist and were published by `as_of`; funded pairs cite their records), reasoning (metrics equal recomputed values; analyzed tests are real; test feasibility arithmetic), decision (budget, scope caps, governing ad limits, eligibility, client ads only, settled and passing evidence) and the output contract. FAIL = a hard check failed; WARN = soft issues only.

## Summary

| Verdict | Cases |
|---|---|
| PASS | 500 |
| WARN | 0 |
| FAIL | 0 |

Contract checks: all passed.

Plans that depart from the rule-based default allocation (LLM applied a request-specific rule): 74.

## Verdict per case

| case_id | verdict | reason | steps |
|---|---|---|---|
| case_36 | PASS | all checks passed (plan departs from the rule-based default []) | 36 tool calls; plan -> verify -> clip |
| case_37 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_38 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_41 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_43 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_44 | PASS | all checks passed (plan departs from the rule-based default []) | 16 tool calls; plan -> verify -> clip |
| case_46 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_47 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_48 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_49 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_50 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_52 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_54 | PASS | all checks passed (plan departs from the rule-based default [('ad_41', 'scope_336', 89), ('ad_42', 'scope_336', 71)]) | 42 tool calls; plan -> verify -> clip |
| case_55 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_57 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_58 | PASS | all checks passed | 27 tool calls; plan -> verify -> clip |
| case_59 | PASS | all checks passed (plan departs from the rule-based default []) | 32 tool calls; plan -> verify -> clip |
| case_60 | PASS | all checks passed | 23 tool calls; plan -> verify -> clip |
| case_61 | PASS | all checks passed (plan departs from the rule-based default [('ad_63', 'scope_1087', 140)]) | 22 tool calls; plan -> verify -> clip |
| case_62 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_63 | PASS | all checks passed (plan departs from the rule-based default [('ad_28', 'scope_345', 83), ('ad_29', 'scope_345', 62)]) | 22 tool calls; plan -> verify -> clip |
| case_64 | PASS | all checks passed (plan departs from the rule-based default [('ad_131', 'scope_1089', 120)]) | 22 tool calls; plan -> verify -> clip |
| case_65 | PASS | all checks passed | 22 tool calls; plan -> verify -> repair -> clip |
| case_67 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_68 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_70 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_71 | PASS | all checks passed (plan departs from the rule-based default [('ad_201', 'scope_1094', 150)]) | 52 tool calls; plan -> verify -> clip |
| case_72 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_73 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_74 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_75 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_76 | PASS | all checks passed | 42 tool calls; plan -> verify -> repair -> clip |
| case_77 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_78 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_80 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_81 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_82 | PASS | all checks passed (plan departs from the rule-based default [('ad_135', 'scope_1381', 72), ('ad_136', 'scope_1382', 53)]) | 17 tool calls; plan -> verify -> clip |
| case_83 | PASS | all checks passed | 47 tool calls; plan -> verify -> repair -> clip |
| case_85 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_86 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_87 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_88 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_89 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_90 | PASS | all checks passed | 58 tool calls; plan -> verify -> clip |
| case_91 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_93 | PASS | all checks passed (plan departs from the rule-based default [('ad_215', 'scope_1108', 155)]) | 22 tool calls; plan -> verify -> clip |
| case_94 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_99 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_100 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_101 | PASS | all checks passed (plan departs from the rule-based default [('ad_101', 'scope_1113', 135)]) | 32 tool calls; plan -> verify -> clip |
| case_102 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_103 | PASS | all checks passed (plan departs from the rule-based default [('ad_54', 'scope_1115', 130)]) | 22 tool calls; plan -> verify -> clip |
| case_106 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_107 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_109 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_111 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_112 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_113 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_114 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_115 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_116 | PASS | all checks passed | 23 tool calls; plan -> verify -> clip |
| case_117 | PASS | all checks passed | 58 tool calls; plan -> verify -> clip |
| case_118 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_119 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_121 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_122 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_123 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_124 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_126 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_127 | PASS | all checks passed (plan departs from the rule-based default [('ad_197', 'scope_1122', 145)]) | 22 tool calls; plan -> verify -> clip |
| case_128 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_129 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_131 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_132 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_133 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_134 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_135 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_138 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_139 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_140 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_141 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_142 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_143 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_145 | PASS | all checks passed (plan departs from the rule-based default []) | 42 tool calls; plan -> verify -> clip |
| case_147 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_148 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_149 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_150 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_151 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_152 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_153 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_155 | PASS | all checks passed | 22 tool calls; plan -> verify -> repair -> clip |
| case_156 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_157 | PASS | all checks passed (plan departs from the rule-based default [('ad_97', 'scope_1141', 130)]) | 22 tool calls; plan -> verify -> clip |
| case_158 | PASS | all checks passed (plan departs from the rule-based default []) | 16 tool calls; plan -> verify -> clip |
| case_160 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_161 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_162 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_164 | PASS | all checks passed (plan departs from the rule-based default [('ad_01', 'scope_400', 120)]) | 22 tool calls; plan -> verify -> repair -> clip |
| case_165 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_166 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_168 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_169 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_170 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_171 | PASS | all checks passed (plan departs from the rule-based default [('ad_67', 'scope_1151', 145)]) | 22 tool calls; plan -> verify -> clip |
| case_172 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_173 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_175 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_176 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_177 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_178 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_179 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_180 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_182 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_183 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_184 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_188 | PASS | all checks passed (plan departs from the rule-based default [('ad_33', 'scope_1156', 150)]) | 22 tool calls; plan -> verify -> clip |
| case_189 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_190 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_191 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_192 | PASS | all checks passed | 52 tool calls; plan -> verify -> repair -> clip |
| case_193 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_195 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_196 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_197 | PASS | all checks passed (plan departs from the rule-based default [('ad_75', 'scope_417', 69), ('ad_76', 'scope_417', 86)]) | 47 tool calls; plan -> verify -> clip |
| case_198 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_199 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_200 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_201 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_202 | PASS | all checks passed | 42 tool calls; plan -> verify -> repair -> clip |
| case_205 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_207 | PASS | all checks passed (plan departs from the rule-based default [('ad_131', 'scope_1394', 70), ('ad_132', 'scope_1395', 50)]) | 17 tool calls; plan -> verify -> clip |
| case_208 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_209 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_210 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_211 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_212 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_213 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_214 | PASS | all checks passed | 68 tool calls; plan -> verify -> clip |
| case_215 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_216 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_217 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_218 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_219 | PASS | all checks passed | 48 tool calls; plan -> verify -> clip |
| case_221 | PASS | all checks passed (plan departs from the rule-based default [('ad_139', 'scope_1396', 75), ('ad_140', 'scope_1397', 55)]) | 17 tool calls; plan -> verify -> clip |
| case_222 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_224 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_225 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_226 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_227 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_228 | PASS | all checks passed (plan departs from the rule-based default [('ad_199', 'scope_1174', 145)]) | 22 tool calls; plan -> verify -> clip |
| case_229 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_231 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_232 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_233 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_234 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_235 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_236 | PASS | all checks passed (plan departs from the rule-based default [('ad_12', 'scope_1179', 130)]) | 42 tool calls; plan -> verify -> clip |
| case_237 | PASS | all checks passed (plan departs from the rule-based default [('ad_21', 'scope_1181', 135)]) | 42 tool calls; plan -> verify -> clip |
| case_238 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_240 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_241 | PASS | all checks passed (plan departs from the rule-based default [('ad_210', 'scope_1186', 140)]) | 22 tool calls; plan -> verify -> clip |
| case_242 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_243 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_244 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_245 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_246 | PASS | all checks passed (plan departs from the rule-based default [('ad_207', 'scope_1190', 125)]) | 22 tool calls; plan -> verify -> clip |
| case_247 | PASS | all checks passed (plan departs from the rule-based default [('ad_131', 'scope_451', 53), ('ad_132', 'scope_451', 67)]) | 22 tool calls; plan -> verify -> clip |
| case_249 | PASS | all checks passed (plan departs from the rule-based default [('ad_193', 'scope_792', 130)]) | 58 tool calls; plan -> verify -> clip |
| case_250 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_251 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_253 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_254 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_255 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_256 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_257 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_258 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_260 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_261 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_263 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_264 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_265 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_266 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_267 | PASS | all checks passed (plan departs from the rule-based default [('ad_46', 'scope_1194', 120)]) | 22 tool calls; plan -> verify -> clip |
| case_268 | PASS | all checks passed (plan departs from the rule-based default [('ad_203', 'scope_1196', 130)]) | 22 tool calls; plan -> verify -> clip |
| case_270 | PASS | all checks passed | 48 tool calls; plan -> verify -> clip |
| case_272 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_273 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_274 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_275 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_276 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_277 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_281 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_282 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_283 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_285 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_287 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_288 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_289 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_290 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_291 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_293 | PASS | all checks passed (plan departs from the rule-based default [('ad_12', 'scope_292', 58), ('ad_13', 'scope_291', 62)]) | 42 tool calls; plan -> verify -> clip |
| case_294 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_295 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_296 | PASS | all checks passed (plan departs from the rule-based default []) | 16 tool calls; plan -> verify -> clip |
| case_297 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_298 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_299 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_300 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_302 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_303 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_304 | PASS | all checks passed (plan departs from the rule-based default [('ad_123', 'scope_1227', 155)]) | 22 tool calls; plan -> verify -> clip |
| case_305 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_306 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_307 | PASS | all checks passed (plan departs from the rule-based default [('ad_41', 'scope_480', 75), ('ad_42', 'scope_480', 85)]) | 42 tool calls; plan -> verify -> clip |
| case_308 | PASS | all checks passed (plan departs from the rule-based default [('ad_131', 'scope_482', 65), ('ad_132', 'scope_482', 55)]) | 22 tool calls; plan -> verify -> clip |
| case_309 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_311 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_312 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_313 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_314 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_315 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_316 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_317 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_318 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_319 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_320 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_322 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_323 | PASS | all checks passed (plan departs from the rule-based default [('ad_01', 'scope_490', 120)]) | 22 tool calls; plan -> verify -> clip |
| case_325 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_326 | PASS | all checks passed (plan departs from the rule-based default [('ad_58', 'scope_1240', 135)]) | 22 tool calls; plan -> verify -> clip |
| case_327 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_328 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_329 | PASS | all checks passed | 23 tool calls; plan -> verify -> clip |
| case_330 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_331 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_332 | PASS | all checks passed (plan departs from the rule-based default [('ad_46', 'scope_1411', 70), ('ad_47', 'scope_1412', 50)]) | 17 tool calls; plan -> verify -> clip |
| case_333 | PASS | all checks passed (plan departs from the rule-based default [('ad_71', 'scope_1414', 65), ('ad_72', 'scope_1413', 85)]) | 17 tool calls; plan -> verify -> clip |
| case_334 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_335 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_336 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_337 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_339 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_340 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_342 | PASS | all checks passed | 48 tool calls; plan -> verify -> clip |
| case_343 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_346 | PASS | all checks passed (plan departs from the rule-based default []) | 42 tool calls; plan -> verify -> clip |
| case_347 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_348 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_349 | PASS | all checks passed | 22 tool calls; plan -> verify -> repair -> clip |
| case_350 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_351 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_352 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_353 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_354 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_355 | PASS | all checks passed | 26 tool calls; plan -> verify -> clip |
| case_358 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_359 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_360 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_361 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_362 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_364 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_365 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_366 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_367 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_370 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_371 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_372 | PASS | all checks passed | 68 tool calls; plan -> verify -> clip |
| case_374 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_375 | PASS | all checks passed (plan departs from the rule-based default [('ad_113', 'scope_1415', 82), ('ad_114', 'scope_1416', 63)]) | 17 tool calls; plan -> verify -> clip |
| case_376 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_377 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_378 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_379 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_380 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_382 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_383 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_384 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_385 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_386 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_387 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_388 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_389 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_390 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_391 | PASS | all checks passed (plan departs from the rule-based default [('ad_220', 'scope_1275', 160)]) | 22 tool calls; plan -> verify -> clip |
| case_392 | PASS | all checks passed (plan departs from the rule-based default [('ad_24', 'scope_1421', 80), ('ad_25', 'scope_1422', 60)]) | 17 tool calls; plan -> verify -> clip |
| case_393 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_394 | PASS | all checks passed | 58 tool calls; plan -> verify -> clip |
| case_395 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_396 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_397 | PASS | all checks passed (plan departs from the rule-based default [('ad_208', 'scope_1277', 160)]) | 22 tool calls; plan -> verify -> clip |
| case_398 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_399 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_400 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_401 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_402 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_404 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_406 | PASS | all checks passed | 22 tool calls; plan -> verify -> repair -> clip |
| case_407 | PASS | all checks passed (plan departs from the rule-based default [('ad_50', 'scope_1279', 125)]) | 22 tool calls; plan -> verify -> clip |
| case_408 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_409 | PASS | all checks passed (plan departs from the rule-based default [('ad_213', 'scope_1281', 120)]) | 22 tool calls; plan -> verify -> clip |
| case_411 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_412 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_413 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_414 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_415 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_416 | PASS | all checks passed (plan departs from the rule-based default [('ad_107', 'scope_1429', 80), ('ad_108', 'scope_1430', 60)]) | 47 tool calls; plan -> verify -> clip |
| case_417 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_418 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_419 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_421 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_422 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_423 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_424 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_425 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_426 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_427 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_429 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_430 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_431 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_432 | PASS | all checks passed | 42 tool calls; plan -> verify -> repair -> clip |
| case_433 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_434 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_435 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_436 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_437 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_438 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_440 | PASS | all checks passed (plan departs from the rule-based default [('ad_28', 'scope_556', 65), ('ad_29', 'scope_556', 80)]) | 22 tool calls; plan -> verify -> clip |
| case_441 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_442 | PASS | all checks passed (plan departs from the rule-based default [('ad_12', 'scope_294', 58), ('ad_13', 'scope_293', 62)]) | 42 tool calls; plan -> verify -> clip |
| case_443 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_444 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_446 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_447 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_448 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_449 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_450 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_451 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_452 | PASS | all checks passed (plan departs from the rule-based default [('ad_71', 'scope_1296', 150)]) | 23 tool calls; plan -> verify -> clip |
| case_453 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_454 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_455 | PASS | all checks passed (plan departs from the rule-based default [('ad_216', 'scope_1301', 120)]) | 52 tool calls; plan -> verify -> clip |
| case_456 | PASS | all checks passed (plan departs from the rule-based default [('ad_195', 'scope_1303', 160)]) | 42 tool calls; plan -> verify -> clip |
| case_457 | PASS | all checks passed | 26 tool calls; plan -> verify -> clip |
| case_458 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_459 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_460 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_461 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_462 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_463 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_464 | PASS | all checks passed | 58 tool calls; plan -> verify -> clip |
| case_465 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_466 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_467 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_468 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_469 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_470 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_471 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_472 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_473 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_474 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_477 | PASS | all checks passed (plan departs from the rule-based default [('ad_12', 'scope_568', 73), ('ad_13', 'scope_568', 57)]) | 42 tool calls; plan -> verify -> clip |
| case_479 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_480 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_481 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_482 | PASS | all checks passed | 32 tool calls; plan -> verify -> clip |
| case_483 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_484 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_485 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_486 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_487 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_488 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_490 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_491 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_492 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_494 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_495 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_497 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_498 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_499 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_500 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_501 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_502 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_503 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_505 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_507 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_510 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_512 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_513 | PASS | all checks passed (plan departs from the rule-based default [('ad_102', 'scope_1323', 135)]) | 32 tool calls; plan -> verify -> clip |
| case_514 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_515 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_516 | PASS | all checks passed (plan departs from the rule-based default [('ad_09', 'scope_1325', 125)]) | 42 tool calls; plan -> verify -> clip |
| case_517 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_518 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_519 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_520 | PASS | all checks passed (plan departs from the rule-based default [('ad_12', 'scope_596', 60), ('ad_13', 'scope_596', 70)]) | 42 tool calls; plan -> verify -> clip |
| case_521 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_522 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_523 | PASS | all checks passed (plan departs from the rule-based default [('ad_85', 'scope_1439', 70), ('ad_86', 'scope_1440', 50)]) | 47 tool calls; plan -> verify -> clip |
| case_525 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_526 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_528 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_529 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_531 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_532 | PASS | all checks passed (plan departs from the rule-based default []) | 36 tool calls; plan -> verify -> clip |
| case_533 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_534 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_535 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_536 | PASS | all checks passed (plan departs from the rule-based default [('ad_205', 'scope_1333', 140)]) | 52 tool calls; plan -> verify -> clip |
| case_537 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_538 | PASS | all checks passed | 58 tool calls; plan -> verify -> clip |
| case_539 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_541 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_542 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_543 | PASS | all checks passed | 68 tool calls; plan -> verify -> clip |
| case_544 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_545 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_546 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_547 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_548 | PASS | all checks passed | 22 tool calls; plan -> verify -> repair -> clip |
| case_550 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_551 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_552 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_553 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_554 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_555 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_556 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_557 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_559 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_561 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_562 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_565 | PASS | all checks passed | 26 tool calls; plan -> verify -> clip |
| case_567 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_568 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_569 | PASS | all checks passed (plan departs from the rule-based default []) | 16 tool calls; plan -> verify -> clip |
| case_570 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_571 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_572 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_573 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_574 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_575 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_576 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_577 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_578 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_579 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_580 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_581 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_582 | PASS | all checks passed | 29 tool calls; plan -> verify -> clip |
| case_584 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_585 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_586 | PASS | all checks passed (plan departs from the rule-based default [('ad_75', 'scope_638', 82), ('ad_76', 'scope_638', 73)]) | 47 tool calls; plan -> verify -> clip |
| case_587 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_588 | PASS | all checks passed (plan departs from the rule-based default [('ad_219', 'scope_1353', 125)]) | 42 tool calls; plan -> verify -> clip |
| case_589 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_590 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_591 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_592 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_593 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_595 | PASS | all checks passed (plan departs from the rule-based default [('ad_71', 'scope_1355', 150)]) | 23 tool calls; plan -> verify -> clip |
| case_596 | PASS | all checks passed | 48 tool calls; plan -> verify -> clip |
| case_597 | PASS | all checks passed | 36 tool calls; plan -> verify -> clip |
| case_598 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_599 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_600 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_601 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_602 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_603 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_604 | PASS | all checks passed (plan departs from the rule-based default [('ad_71', 'scope_644', 150)]) | 23 tool calls; plan -> verify -> clip |
| case_605 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_606 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_607 | PASS | all checks passed | 28 tool calls; plan -> verify -> clip |
| case_608 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_609 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_610 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_611 | PASS | all checks passed | 38 tool calls; plan -> verify -> clip |
| case_612 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_613 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_614 | PASS | all checks passed (plan departs from the rule-based default [('ad_21', 'scope_1373', 116), ('ad_23', 'scope_1373', 19)]) | 42 tool calls; plan -> verify -> clip |
| case_617 | PASS | all checks passed | 37 tool calls; plan -> verify -> clip |
| case_618 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_619 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_620 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_621 | PASS | all checks passed | 46 tool calls; plan -> verify -> clip |
| case_622 | PASS | all checks passed | 17 tool calls; plan -> verify -> clip |
| case_624 | PASS | all checks passed | 68 tool calls; plan -> verify -> clip |
| case_625 | PASS | all checks passed (plan departs from the rule-based default [('ad_75', 'scope_1375', 155)]) | 47 tool calls; plan -> verify -> clip |
| case_626 | PASS | all checks passed (plan departs from the rule-based default []) | 22 tool calls; plan -> verify -> clip |
| case_627 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_628 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_629 | PASS | all checks passed | 42 tool calls; plan -> verify -> clip |
| case_631 | PASS | all checks passed | 22 tool calls; plan -> verify -> clip |
| case_632 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_634 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_635 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_638 | PASS | all checks passed | 26 tool calls; plan -> verify -> clip |
| case_639 | PASS | all checks passed (plan departs from the rule-based default [('ad_188', 'scope_1455', 150)]) | 27 tool calls; plan -> verify -> clip |
| case_640 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_641 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
| case_642 | PASS | all checks passed | 52 tool calls; plan -> verify -> repair -> clip |
| case_643 | PASS | all checks passed | 52 tool calls; plan -> verify -> clip |
