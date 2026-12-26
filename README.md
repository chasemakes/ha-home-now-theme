# Home now

A calm theme for Home Assistant. Charcoal and lamplight in the dark, warm paper in the light. Rounded cards, no outlines, soft state colors.

It covers dashboards, Settings, pop-ups, buttons and form fields, and follows each device's light or dark setting.

## Install

1. In Home Assistant open **Settings > Marketplace**, choose **Add from link** and paste this repository's address.
2. Download **Home now**.
3. Pick **Home now** as the theme in your user profile, or make it the default for everyone with the `frontend.set_theme` action.

The theme asks for the Figtree font and falls back to Home Assistant's own font when Figtree isn't available.

## Check

`python3 tools/check.py` confirms that both modes define the same colors and that text is readable on every background it sits on.
