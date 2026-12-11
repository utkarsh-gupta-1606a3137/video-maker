# Explain a fan controller with two passes through the same temperature

This example uses an illustrative controller. Keep the method and derive
the objects, actions, and words from the current lesson.

**Supplied lesson content.** A controller turns a fan on at 30 °C or higher and off at 28 °C or lower. Between the two thresholds, the fan keeps its previous state.

**Viewer outcome.** Predict whether the fan is on at 29 °C after the room warms from 28 °C or cools from 30 °C. Explain why the answers differ.

## Explanation outline

Follow the fan as the room warms from 28 °C to 29 °C. Then follow it from 30 °C
back down to 29 °C. Compare the two views at the shared temperature before
naming the rule. The state at 29 °C depends on whether the fan was already on.

## Paired script

The beat IDs are for cue references.

| Narration — spoken | Visual intent — not spoken |
| --- | --- |
| **B01.N01** “It’s 28 degrees, and the fan is off. The room warms to 29. The fan stays off.” | Show a thermometer and a stationary fan. On “warms to 29,” move the indicator from 28 to 29. Keep the fan still and hold this state. |
| **B02.N01** “At 30 degrees, the fan starts. The room cools to 29 again. The fan keeps running.” | Keep the same view. Move the indicator to 30 and start the blades on “the fan starts.” Then move the indicator back to 29 with the blades still turning. |
| **B03.N01** “At 29 degrees, we saw two different results. The fan switches on at 30 or above and off at 28 or below. In between, it keeps its previous state. That’s hysteresis.” | On “two different results,” show both 29 °C cases together. Label them “Warming from 28” and “Cooling from 30.” Keep one fan still and the other turning. Mark each switch point as the voice names it. |
