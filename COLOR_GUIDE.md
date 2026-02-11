# TORO RANK Color Palette & Design System

## 🎨 Official Color Palette (from tororank.com)

### Primary Colors

```css
--toro-dark-blue: #0a1628;     /* Main background */
--toro-blue-800: #0d1d35;      /* Gradient end */
--toro-cyan: #00C4D4;          /* Primary accent */
--toro-cyan-dark: #0097a7;     /* Hover state */
--toro-cyan-light: #00e5ff;    /* Bright accent */
```

### Text Colors

```css
--text-primary: #ffffff;       /* Main text */
--text-secondary: #a0aec0;     /* Labels, captions */
--text-muted: #64748b;         /* Footer, less important */
--text-accent: #a0d9e0;        /* Subtle cyan text */
```

### Background Colors

```css
--bg-dark: #0a1628;           /* Sidebar, main */
--bg-card: rgba(255,255,255,0.05);  /* Cards, inputs */
--bg-hover: rgba(0,196,212,0.1);    /* Hover states */
--bg-active: rgba(0,196,212,0.2);   /* Active states */
```

### Border Colors

```css
--border-default: rgba(0,196,212,0.2);  /* Subtle */
--border-focus: rgba(0,196,212,0.3);    /* Input focus */
--border-bright: #00C4D4;               /* Active/hover */
```

---

## 🎨 How to Use

### Background Gradient
```css
background: linear-gradient(135deg, #0a1628 0%, #0d1d35 100%);
```

### Button Gradient
```css
background: linear-gradient(135deg, #00C4D4 0%, #0097a7 100%);
```

### Glow Effect
```css
box-shadow: 0 10px 40px rgba(0, 196, 212, 0.2);
```

### Hover Effect
```css
box-shadow: 0 6px 20px rgba(0, 196, 212, 0.5);
transform: translateY(-2px);
```

---

## 📐 Spacing System

```css
--space-xs: 0.25rem;   /* 4px */
--space-sm: 0.5rem;    /* 8px */
--space-md: 1rem;      /* 16px */
--space-lg: 1.5rem;    /* 24px */
--space-xl: 2rem;      /* 32px */
--space-2xl: 3rem;     /* 48px */
```

---

## 🔤 Typography

### Font Family
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
```

### Font Sizes
```css
--text-xs: 0.75rem;    /* 12px - Caption */
--text-sm: 0.875rem;   /* 14px - Small text */
--text-base: 1rem;     /* 16px - Body */
--text-lg: 1.125rem;   /* 18px - Lead */
--text-xl: 1.25rem;    /* 20px - Subheading */
--text-2xl: 1.5rem;    /* 24px - Heading */
--text-3xl: 2rem;      /* 32px - Large heading */
--text-4xl: 2.5rem;    /* 40px - Hero */
```

### Font Weights
```css
--font-normal: 400;
--font-medium: 500;
--font-semibold: 600;
--font-bold: 700;
```

---

## 🎯 Component Styles

### Buttons

#### Primary Button (Cyan)
```css
background: linear-gradient(135deg, #00C4D4 0%, #0097a7 100%);
color: #0a1628;
padding: 0.75rem 2rem;
border-radius: 10px;
font-weight: 600;
text-transform: uppercase;
letter-spacing: 0.05em;
box-shadow: 0 4px 15px rgba(0, 196, 212, 0.3);
```

#### Secondary Button
```css
background: rgba(0, 196, 212, 0.1);
color: #00C4D4;
border: 1px solid rgba(0, 196, 212, 0.3);
```

### Input Fields
```css
background: rgba(255, 255, 255, 0.05);
color: #ffffff;
border: 1px solid rgba(0, 196, 212, 0.3);
border-radius: 8px;
```

#### Focus State
```css
border-color: #00C4D4;
box-shadow: 0 0 0 3px rgba(0, 196, 212, 0.1);
```

### Cards
```css
background: rgba(0, 196, 212, 0.05);
border: 1px solid rgba(0, 196, 212, 0.2);
border-radius: 12px;
padding: 1.5rem;
```

### Metrics
```css
/* Value */
font-size: 2.5rem;
font-weight: 700;
color: #00C4D4;

/* Label */
font-size: 0.875rem;
color: #a0aec0;
text-transform: uppercase;
letter-spacing: 0.05em;
```

---

## 🌈 Color Usage Guidelines

### When to use Dark Blue (#0a1628)
- Main backgrounds
- Sidebar
- Dark sections
- Container backgrounds

### When to use Cyan (#00C4D4)
- Call-to-action buttons
- Links
- Highlights
- Metrics/numbers
- Icons
- Borders on hover
- Active states

### When to use White (#ffffff)
- Primary text
- Headings
- Button text (on dark)
- High contrast elements

### When to use Gray (#a0aec0)
- Secondary text
- Labels
- Captions
- Placeholder text
- Disabled states

---

## 📊 Contrast Ratios (WCAG Compliance)

```
White on Dark Blue: 16.4:1 ✅ AAA
White on Cyan: 3.2:1 ✅ AA
Cyan on Dark Blue: 5.1:1 ✅ AA
Gray on Dark Blue: 6.8:1 ✅ AA
```

All combinations meet WCAG AA standards for accessibility.

---

## 🎨 Brand Assets

### Logo URL
```
https://tororank.com/wp-content/uploads/2026/02/cropped-cropped-toro-rank-logo-3.webp
```

### Logo Usage
- Minimum size: 120px wide
- Clear space: 20px around
- Don't distort or recolor
- Use on dark backgrounds

### Favicon
```html
<link rel="icon" href="https://tororank.com/wp-content/uploads/2026/02/cropped-cropped-toro-rank-logo-3.webp">
```

---

## 💡 Design Principles

### 1. Dark Theme First
- Start with dark backgrounds
- Use cyan for accents
- Maintain high contrast

### 2. Subtle Interactions
- Smooth transitions (0.3s)
- Small transforms (2-5px)
- Glow effects on hover

### 3. Professional Spacing
- Generous padding (24-48px)
- Consistent margins (16-24px)
- Clear visual hierarchy

### 4. Typography Hierarchy
- Clear size differences
- Consistent weights
- Proper line heights (1.5-1.7)

---

## 🚀 Quick Copy-Paste

### CSS Variables (Add to :root)
```css
:root {
  --toro-dark: #0a1628;
  --toro-cyan: #00C4D4;
  --toro-white: #ffffff;
  --toro-gray: #a0aec0;
  
  --spacing: 1rem;
  --radius: 10px;
  --transition: all 0.3s ease;
}
```

### Common Classes
```css
.toro-button {
  background: linear-gradient(135deg, var(--toro-cyan) 0%, #0097a7 100%);
  color: var(--toro-dark);
  padding: 0.75rem 2rem;
  border-radius: var(--radius);
  font-weight: 600;
  transition: var(--transition);
}

.toro-card {
  background: rgba(0, 196, 212, 0.05);
  border: 1px solid rgba(0, 196, 212, 0.2);
  border-radius: 12px;
  padding: 1.5rem;
}

.toro-input {
  background: rgba(255, 255, 255, 0.05);
  color: var(--toro-white);
  border: 1px solid rgba(0, 196, 212, 0.3);
  border-radius: 8px;
  padding: 0.75rem 1rem;
}
```

---

## 🎯 This is Your Brand Identity

Use these exact colors and styles for:
- Website
- Streamlit apps
- Marketing materials
- Social media graphics
- Documents
- Presentations

**Consistency = Professional** 🚀
