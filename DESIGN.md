---
name: Cyber-Midnight Tactical
colors:
  surface: '#0b1326'
  surface-dim: '#0b1326'
  surface-bright: '#31394d'
  surface-container-lowest: '#060e20'
  surface-container-low: '#131b2e'
  surface-container: '#171f33'
  surface-container-high: '#222a3d'
  surface-container-highest: '#2d3449'
  on-surface: '#dae2fd'
  on-surface-variant: '#bbc9cd'
  inverse-surface: '#dae2fd'
  inverse-on-surface: '#283044'
  outline: '#859397'
  outline-variant: '#3c494c'
  surface-tint: '#2fd9f4'
  primary: '#8aebff'
  on-primary: '#00363e'
  primary-container: '#22d3ee'
  on-primary-container: '#005763'
  inverse-primary: '#006877'
  secondary: '#ffb95f'
  on-secondary: '#472a00'
  secondary-container: '#ee9800'
  on-secondary-container: '#5b3800'
  tertiary: '#ffd6a3'
  on-tertiary: '#462b00'
  tertiary-container: '#ffb13b'
  on-tertiary-container: '#6e4600'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#a2eeff'
  primary-fixed-dim: '#2fd9f4'
  on-primary-fixed: '#001f25'
  on-primary-fixed-variant: '#004e5a'
  secondary-fixed: '#ffddb8'
  secondary-fixed-dim: '#ffb95f'
  on-secondary-fixed: '#2a1700'
  on-secondary-fixed-variant: '#653e00'
  tertiary-fixed: '#ffddb5'
  tertiary-fixed-dim: '#ffb957'
  on-tertiary-fixed: '#2a1800'
  on-tertiary-fixed-variant: '#643f00'
  background: '#0b1326'
  on-background: '#dae2fd'
  surface-variant: '#2d3449'
typography:
  headline-lg:
    fontFamily: Geist
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Geist
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Geist
    fontSize: 18px
    fontWeight: '600'
    lineHeight: '1.4'
    letterSpacing: 0.02em
  body-lg:
    fontFamily: JetBrains Mono
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
    letterSpacing: 0em
  body-md:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
    letterSpacing: 0em
  body-sm:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: '1.5'
    letterSpacing: 0.01em
  label-caps:
    fontFamily: Geist
    fontSize: 11px
    fontWeight: '800'
    lineHeight: '1'
    letterSpacing: 0.1em
  headline-lg-mobile:
    fontFamily: Geist
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.2'
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  container-max: 1440px
  gutter: 16px
---

## Brand & Style
The design system is engineered for high-stakes environments where data density and rapid cognitive processing are critical. It employs a **Cyber-Midnight** aesthetic—a fusion of modern minimalism and technical brutalism. The interface is designed to evoke a sense of absolute control, precision, and mission-critical reliability. 

The visual language prioritizes utility over decoration, utilizing sharp geometries and a dark, low-fatigue surface to make high-priority data points "pop" with electric intensity. This system is intended for technical operators, security analysts, and engineers who require a high-trust environment that remains legible during long-duration monitoring.

## Colors
The palette is built upon a foundation of deep charcoal to minimize ocular strain in low-light environments. 
- **Surface (#0f172a):** The primary canvas. Use for background layers and deep-level containers.
- **Electric Cyan (#22d3ee):** Reserved strictly for primary actions, active states, and successful system confirmations.
- **Warning Amber (#f59e0b):** A high-priority accent for alerts, warnings, and critical data discrepancies. Use sparingly to maintain its psychological impact.
- **Typography:** Primary information uses crisp white for maximum contrast. Secondary data and metadata utilize Slate-400 to establish a clear information hierarchy.

## Typography
This design system utilizes a dual-font strategy. **Geist** provides a clean, technical sans-serif feel for headers and navigation, ensuring professional readability. **JetBrains Mono** is used for all body text and data values to emphasize the system's technical DNA and ensure that alphanumeric characters (like 0 vs O) are never confused.

- Use **Label-Caps** for table headers, small metadata tags, and non-interactive UI labels.
- Use **JetBrains Mono** for any numerical data or status codes.
- Headings should be kept concise; let the data provide the context.

## Layout & Spacing
The layout follows a high-density **4px baseline grid**. This allows for a massive amount of information to be displayed without visual clutter. 

- **Desktop:** 12-column grid with 16px gutters. Margins are fixed at 24px to maximize screen real estate.
- **Information Density:** Use compact padding (8px or 12px) for internal card elements to ensure "at-a-glance" monitoring.
- **Reflow:** On mobile, columns collapse to a single stack, and horizontal scrolling is permitted for large data tables to maintain data integrity.

## Elevation & Depth
Depth is achieved through **Tonal Layering** and **Subtle Glows** rather than traditional shadows.
- **Base Level:** The background surface (#0f172a).
- **Level 1 (Cards/Panels):** Raised using a slightly lighter fill (#1e293b) and a 1px solid border (#334155).
- **Active State (The "Glow"):** When an element is focused or active, apply a 1px border of Electric Cyan with a subtle `box-shadow: 0 0 8px rgba(34, 211, 238, 0.4)`.
- Avoid heavy blurs or skeuomorphism. Surfaces should feel like "sheets" of hardware.

## Shapes
The design system utilizes a **Sharp (0px)** radius for all primary UI components to reinforce the "tactical hardware" metaphor. 
- Rectangular buttons, input fields, and panels reflect a precision-milled aesthetic.
- Only use circular shapes for status indicators (LED style) or user avatars to distinguish "organic" elements from "system" elements.

## Components
- **Buttons:** Primary buttons use a solid Electric Cyan fill with black text. Secondary buttons use a transparent background with a 1px Cyan border. Use a "corner-cut" clip-path effect for high-tier actions to add tactical flair.
- **Inputs:** Dark backgrounds with a 1px Slate border. On focus, the border transitions to Cyan with the signature subtle glow.
- **Data Tables:** High-density rows (32px height). Use zebra-striping with a 2% opacity difference. Borders should only be horizontal.
- **Status Chips:** Small, rectangular tags. Success = Cyan, Warning = Amber, Critical = Red. Use a 10% opacity background of the color with a 100% opacity 1px left-hand border.
- **Cards:** No rounded corners. 1px border (#1e293b). Title bars should have a slightly darker header background to separate labels from content.
- **Gauges:** Use thin, 2px stroke lines for data visualization. Avoid filled charts; prefer "hollow" or "wireframe" visual styles.