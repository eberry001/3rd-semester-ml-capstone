# When the Weather Turns: What 1,000 Daily Readings Can Tell Us

*Spotting extremes, filling gaps and knowing when not to trust a model*

A freezing night arrives. Homes switch on their heaters, electricity demand climbs, and the people running the grid need to know what they’re dealing with. Now imagine one of their weather sensors is wrong. Would anyone notice?

## The problem

Weather agencies and energy operators rely on daily sensor readings to plan ahead. Bad or missing readings can lead to poor decisions. I set out to answer four questions:

- Are there distinct types of weather day?
- Which readings look unusual?
- Can we estimate temperature from other measurements?
- Can we tell whether it was a rainy day?

## Why it matters to a business

Knowing how extreme conditions look can help a team decide what to watch for. Catching a suspicious reading can stop an error spreading into reports and forecasts.

## The data

I used 1,000 daily observations from 205 NOAA weather stations, covering January to August 2025. They include temperature, moisture, pressure, wind, visibility and rainfall.

The data was far from neat. Codes such as 999.9 stood for “not measured”. Many pressure readings had lost their leading “1000”. More than half the visibility values were missing. These had to be dealt with before any result could be trusted.

## Three kinds of day

Without being given any labels, the computer sorted the days into groups. This is called clustering. It’s like sorting a pile of laundry into similar colours without being told which colours to use. Three groups made practical sense: **mild and calm**, **cold and still**, and **windy and chilly**.

![Map of the three weather groups](../reports/figures/05_weather_map.png)

*Days fall into three broad types; circles mark the unusual ones.*

The strangest readings included a still day at −55 °F and a day with fierce wind. They appear to be real extremes, but station records would be needed to confirm it.

## Estimating temperature

On stations it had never seen, my chosen model was typically off by **4.2 °F**. Simply guessing the average was off by 22.7 °F. This estimates the same day’s temperature; it doesn’t forecast tomorrow’s.

![Estimated against actual temperature](../reports/figures/06_temperature_errors.png)

*Estimates generally stay close to the real values.*

## The harder question: did it rain?

Only 8 in every 100 observations recorded rain or drizzle. A model could always say “no rain”, look about 92% accurate and be useless.

Think of a smoke alarm. **Recall** asks how many real fires it catches. **Precision** asks how many alarms were real. My model caught **13 of 19** rainy days in the final test, but it also raised **25 false alarms**, so only about 1 alarm in 3 was real.

![Right and wrong rain predictions](../reports/figures/07_confusion_matrix.png)

*Most rainy days were caught, but false alarms were common.*

## Testing fairly

A model can “overfit”, like a student who memorises past answers but struggles with new questions. To check for this, I tested on weather stations the model had never seen.

## What I’d do next

- **Use temperature estimates** to help fill gaps, clearly marked as estimates.
- **Review unusual readings** before removing them.
- **Treat rain alerts as prompts to check**, not final answers.
- **Collect more history** before attempting real forecasting.

## The limits

This covers only eight months, with few readings per station. The rain test is small. Where a clue was missing, I used the typical (middle) value from the training data and flagged that it had been missing. The real value could have been quite different.
Rain is rare, at only 8 in 100 records, which makes it harder to learn.
A useful model doesn’t just give answers. It also shows us how far to trust them.
