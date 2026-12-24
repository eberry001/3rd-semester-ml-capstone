# Learning notes: questions an examiner may ask

Why split by station? 
Ans- Rows from one station are alike, so sharing a station between training and test would make the score look too good.

What is leakage? 
Ans- The model learning something from the test data. Our filling and scaling are learned from training rows only.

Why were `max` and `min` removed? 
Ans- They almost give away the average temperature.

Why was `prcp` removed for rain? 
Ans- Rainfall amount is nearly the answer itself.

Why not accuracy? 
Ans- Always saying "no rain" is about 92% accurate and finds no rain.

Why k = 3? 
Ans- Silhouette was 0.378, close to k = 2 (0.391) and far above k = 4 (0.219).

Why Ridge and not Random Forest for temperature? 
Ans- It had the lower cross-validation error (5.32 against 5.50 °F).

Why is the test error (4.2) lower than the cross-validation error (5.3)? 
Ans- The 41 test stations were probably easier than average. Quote both honestly.

What does the rain threshold of 0.60 mean? 
Ans- We say "rain" only when the model's chance is at least 60%. It was chosen from training data.

Did PCA or clusters help? 
Ans- Not in any meaningful way.

Biggest weakness? 
Ans- Only 19 rainy days in the test set.
