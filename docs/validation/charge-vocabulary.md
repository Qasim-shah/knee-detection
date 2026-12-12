# The word that joined two charging sessions

A session report counts five straight minutes of charging. The source log contains a discharge between two one-minute sessions. Rebuild the session boundaries from the status vocabulary.

## Freeze the timing convention

The first row establishes time zero. Each subsequent status describes the **preceding** one-minute interval. In this fictional feed, only the exact states “charging” and “charge” indicate active charging. “Plugged” denotes a cable connection with no current. Unknown states require a separate review flag.

| End minute | State | Active under the feed contract |
|---:|---|---|
| 0 | idle | no elapsed time |
| 1 | charging | yes |
| 2 | plugged | no |
| 3 | discharge | no |
| 4 | not_charged | no |
| 5 | charge | yes |
| 6 | idle | no |

## Trace the parser

Try a broad parser that recognizes the substring “charge” and also accepts “charging”, “plugged_in” and “plugged”. The substring catches both **discharge** and **not_charged**. The explicit list counts the connected minute. Every interval from minute 1 through minute 5 now appears active.

Merge neighboring active intervals, including a run still open at the end of the file.

| Result | Broad match | Feed dictionary |
|---|---:|---:|
| Sessions | 1 | 2 |
| Mean duration | 5 min | 1 min |
| Fraction of elapsed time | 83.33% | 33.33% |

The broad match overstates duration and understates event count. Correcting only the total minutes would leave the session statistic wrong.

## Check a dictionary change

Replace the minute 3 state with “charge”. Under the feed contract there are now three isolated sessions. Drop the final idle row and confirm the last session is still counted. Then try an unfamiliar value such as “waiting”. Mark its minute unknown rather than silently treating it as confirmed idle.

Keep the dictionary version and the meaning of each interval boundary with the summary. Another provider may legitimately use a connection state as a charging proxy. That is a separate measurement definition.

---

Battery Knee Lab · Synthetic reference case for [\_compute\_telematics\_features](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L347). All values are invented for this check.
