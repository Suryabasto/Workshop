# 📐 UI Wireframes - Quick Reference
## Employee Management System

---

## 1. LOGIN PAGE

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║                  GRADIENT BACKGROUND (#667eea → #764ba2)      ║
║                                                               ║
║           ╔═══════════════════════════════════╗              ║
║           ║                                   ║              ║
║           ║   Employee Management System      ║              ║
║           ║   Please login to continue        ║              ║
║           ║                                   ║              ║
║           ║   Username                        ║              ║
║           ║   ┌──────────────────────────┐   ║              ║
║           ║   │                          │   ║              ║
║           ║   └──────────────────────────┘   ║              ║
║           ║                                   ║              ║
║           ║   Password                        ║              ║
║           ║   ┌──────────────────────────┐   ║              ║
║           ║   │ ••••••••                 │   ║              ║
║           ║   └──────────────────────────┘   ║              ║
║           ║                                   ║              ║
║           ║   ┌──────────────────────────┐   ║              ║
║           ║   │        Login             │   ║              ║
║           ║   └──────────────────────────┘   ║              ║
║           ║                                   ║              ║
║           ║  ─────────────────────────────   ║              ║
║           ║  Default: admin / admin123       ║              ║
║           ╚═══════════════════════════════════╝              ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

**Components Used:**
- Login Card (420px max-width)
- Text Inputs
- Primary Button
- Informational Text

---

## 2. DASHBOARD PAGE

```
╔═════════════════════════════════════════════════════════════════════════════╗
║ HEADER                                                                      ║
║ ┌─────────────────────────────────────────────────────────────────────────┐ ║
║ │ 🏢 Employee Management System    Welcome, admin  │ Logout │           │ ║
║ └─────────────────────────────────────────────────────────────────────────┘ ║
║                                                                             ║
║ NAVIGATION                                                                  ║
║ ┌─────────────────────────────────────────────────────────────────────────┐ ║
║ │ [Dashboard] * │ Employees │                                            │ ║
║ └─────────────────────────────────────────────────────────────────────────┘ ║
║                                                                             ║
║ MAIN CONTENT                                                                ║
║ ╔═══════════════════════════════════════════════════════════════════════╗ ║
║ ║ Dashboard                                                             ║ ║
║ ║                                                                       ║ ║
║ ║ STATISTICS GRID (4 Columns)                                          ║ ║
║ ║ ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐             ║ ║
║ ║ │ 👥       │  │ 💰       │  │ 🆕       │  │ 🏢       │             ║ ║
║ ║ │          │  │          │  │          │  │          │             ║ ║
║ ║ │   156    │  │ $75,500  │  │    12    │  │    8     │             ║ ║
║ ║ │Total Emp │  │Avg Salary│  │  Recent  │  │   Dept   │             ║ ║
║ ║ └──────────┘  └──────────┘  └──────────┘  └──────────┘             ║ ║
║ ║                                                                       ║ ║
║ ║ CHARTS SECTION (2 Columns)                                           ║ ║
║ ║ ┌────────────────────────┐  ┌────────────────────────┐              ║ ║
║ ║ │ Employees by Dept      │  │ Employees by Role      │              ║ ║
║ ║ │                        │  │                        │              ║ ║
║ ║ │ Engineering      45    │  │ Software Eng     38    │              ║ ║
║ ║ │ Sales            32    │  │ Sales Rep        25    │              ║
║ ║ │ Marketing        28    │  │ Marketing Mgr    18    │              ║ ║
║ ║ │ HR               15    │  │ HR Specialist    12    │              ║ ║
║ ║ │                        │  │                        │              ║ ║
║ ║ └────────────────────────┘  └────────────────────────┘              ║ ║
║ ║                                                                       ║ ║
║ ║ QUICK ACTIONS                                                         ║ ║
║ ║ ┌────────────────────────┐                                           ║ ║
║ ║ │ [View All Employees]   │                                           ║ ║
║ ║ └────────────────────────┘                                           ║ ║
║ ╚═══════════════════════════════════════════════════════════════════════╝ ║
╚═════════════════════════════════════════════════════════════════════════════╝
```

**Components Used:**
- App Header (fixed)
- Navigation Tabs
- Stat Cards (4x)
- Chart Cards (2x)
- Quick Action Buttons

---

## 3. EMPLOYEE LIST PAGE

```
╔═════════════════════════════════════════════════════════════════════════════╗
║ HEADER                                                                      ║
║ ┌─────────────────────────────────────────────────────────────────────────┐ ║
║ │ 🏢 Employee Management System    Welcome, admin  │ Logout │           │ ║
║ └─────────────────────────────────────────────────────────────────────────┘ ║
║                                                                             ║
║ NAVIGATION                                                                  ║
║ ┌─────────────────────────────────────────────────────────────────────────┐ ║
║ │ Dashboard │ [Employees] *                                               │ ║
║ └─────────────────────────────────────────────────────────────────────────┘ ║
║                                                                             ║
║ MAIN CONTENT                                                                ║
║ ╔═══════════════════════════════════════════════════════════════════════╗ ║
║ ║ Employee List                           ┌─────────────────────┐       ║ ║
║ ║                                          │ + Add Employee      │       ║ ║
║ ║                                          └─────────────────────┘       ║ ║
║ ║                                                                        ║ ║
║ ║ SEARCH & FILTERS                                                       ║ ║
║ ║ ┌──────────────────────────────────────────────────────────────────┐  ║ ║
║ ║ │ ┌────────────┐ ┌──────────┐ ┌──────────┐ ┌──────┐             │  ║ ║
║ ║ │ │ Search...  │ │All Dept ▼│ │All Role▼ │ │Reset │             │  ║ ║
║ ║ │ └────────────┘ └──────────┘ └──────────┘ └──────┘             │  ║ ║
║ ║ └──────────────────────────────────────────────────────────────────┘  ║ ║
║ ║                                                                        ║ ║
║ ║ Total: 156 employees                                                   ║ ║
║ ║                                                                        ║ ║
║ ║ EMPLOYEE TABLE                                                         ║ ║
║ ║ ┌──────────────────────────────────────────────────────────────────┐  ║ ║
║ ║ │ID│Name     │Email      │Dept  │Role   │Hire Date│Salary │Actions│  ║ ║
║ ║ ├──────────────────────────────────────────────────────────────────┤  ║ ║
║ ║ │1 │John Doe │john@...   │Eng   │SW Eng │Jan 15   │$85,000│[E][D]│  ║ ║
║ ║ │2 │Jane S.  │jane@...   │Sales │Mgr    │Feb 20   │$75,000│[E][D]│  ║ ║
║ ║ │3 │Mike J.  │mike@...   │Mkt   │Spec   │Mar 10   │$65,000│[E][D]│  ║ ║
║ ║ │4 │Sarah W. │sarah@...  │HR    │Dir    │Apr 05   │$90,000│[E][D]│  ║ ║
║ ║ │5 │Tom B.   │tom@...    │Eng   │Dev    │May 12   │$70,000│[E][D]│  ║ ║
║ ║ └──────────────────────────────────────────────────────────────────┘  ║ ║
║ ╚═══════════════════════════════════════════════════════════════════════╝ ║
╚═════════════════════════════════════════════════════════════════════════════╝

[E] = Edit Button (Blue)
[D] = Delete Button (Red)
```

**Components Used:**
- App Header
- Navigation Tabs
- Page Header with Action Button
- Search Input
- Filter Dropdowns
- Data Table
- Action Buttons

---

## 4. ADD/EDIT EMPLOYEE MODAL

```
╔═════════════════════════════════════════════════════════════════════════════╗
║                                                                             ║
║                     MODAL OVERLAY (Semi-transparent)                        ║
║                                                                             ║
║                   ╔═══════════════════════════════════╗                     ║
║                   ║ Add Employee                  [×] ║                     ║
║                   ╠═══════════════════════════════════╣                     ║
║                   ║                                   ║                     ║
║                   ║ Name *                            ║                     ║
║                   ║ ┌───────────────────────────────┐ ║                     ║
║                   ║ │                               │ ║                     ║
║                   ║ └───────────────────────────────┘ ║                     ║
║                   ║                                   ║                     ║
║                   ║ Email *                           ║                     ║
║                   ║ ┌───────────────────────────────┐ ║                     ║
║                   ║ │                               │ ║                     ║
║                   ║ └───────────────────────────────┘ ║                     ║
║                   ║                                   ║                     ║
║                   ║ Department *        Role *        ║                     ║
║                   ║ ┌──────────────┐  ┌─────────────┐ ║                     ║
║                   ║ │              │  │             │ ║                     ║
║                   ║ └──────────────┘  └─────────────┘ ║                     ║
║                   ║                                   ║                     ║
║                   ║ Hire Date *         Salary *      ║                     ║
║                   ║ ┌──────────────┐  ┌─────────────┐ ║                     ║
║                   ║ │              │  │             │ ║                     ║
║                   ║ └──────────────┘  └─────────────┘ ║                     ║
║                   ║                                   ║                     ║
║                   ╠═══════════════════════════════════╣                     ║
║                   ║                                   ║                     ║
║                   ║         ┌────────┐  ┌──────────┐ ║                     ║
║                   ║         │ Cancel │  │   Save   │ ║                     ║
║                   ║         └────────┘  └──────────┘ ║                     ║
║                   ╚═══════════════════════════════════╝                     ║
║                                                                             ║
╚═════════════════════════════════════════════════════════════════════════════╝
```

**Components Used:**
- Modal Overlay
- Modal Content Card
- Form Inputs (text, email, date, number)
- 2-Column Form Grid
- Secondary Button (Cancel)
- Primary Button (Save)

---

## 5. DELETE CONFIRMATION MODAL

```
╔═════════════════════════════════════════════════════════════════════════════╗
║                                                                             ║
║                     MODAL OVERLAY (Semi-transparent)                        ║
║                                                                             ║
║                        ╔═══════════════════════╗                            ║
║                        ║ Confirm Delete    [×] ║                            ║
║                        ╠═══════════════════════╣                            ║
║                        ║                       ║                            ║
║                        ║ Are you sure you want ║                            ║
║                        ║ to delete this        ║                            ║
║                        ║ employee?             ║                            ║
║                        ║                       ║                            ║
║                        ║ ⚠ This action cannot  ║                            ║
║                        ║   be undone.          ║                            ║
║                        ║                       ║                            ║
║                        ╠═══════════════════════╣                            ║
║                        ║                       ║                            ║
║                        ║ ┌────────┐ ┌────────┐║                            ║
║                        ║ │ Cancel │ │ Delete │║                            ║
║                        ║ └────────┘ └────────┘║                            ║
║                        ╚═══════════════════════╝                            ║
║                                                                             ║
╚═════════════════════════════════════════════════════════════════════════════╝
```

**Components Used:**
- Modal Overlay
- Small Modal Card (400px)
- Warning Text
- Secondary Button (Cancel)
- Danger Button (Delete)

---

## 6. MOBILE LAYOUT (< 768px)

### Login Page (Mobile)
```
┌─────────────────────┐
│  Gradient BG        │
│                     │
│  ┌───────────────┐  │
│  │ Login Card    │  │
│  │               │  │
│  │ [Logo/Title]  │  │
│  │               │  │
│  │ Username:     │  │
│  │ [__________]  │  │
│  │               │  │
│  │ Password:     │  │
│  │ [__________]  │  │
│  │               │  │
│  │ [Login Btn]   │  │
│  │               │  │
│  │ Default creds │  │
│  └───────────────┘  │
│                     │
└─────────────────────┘
```

### Dashboard (Mobile)
```
┌─────────────────────┐
│ HEADER              │
│ ┌─────────────────┐ │
│ │ EMS             │ │
│ │ admin | Logout  │ │
│ └─────────────────┘ │
│                     │
│ NAV                 │
│ [Dashboard*] [Emp]  │
│                     │
│ STATS (Stacked)     │
│ ┌─────────────────┐ │
│ │ 👥    156       │ │
│ │ Total Employees │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ 💰  $75,500     │ │
│ │ Average Salary  │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ 🆕    12        │ │
│ │ Recent Hires    │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ 🏢     8        │ │
│ │ Departments     │ │
│ └─────────────────┘ │
│                     │
│ CHARTS (Stacked)    │
│ ┌─────────────────┐ │
│ │ By Department   │ │
│ │ [Chart Data]    │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ By Role         │ │
│ │ [Chart Data]    │ │
│ └─────────────────┘ │
└─────────────────────┘
```

### Employee List (Mobile)
```
┌─────────────────────┐
│ HEADER              │
│ ┌─────────────────┐ │
│ │ EMS             │ │
│ │ admin | Logout  │ │
│ └─────────────────┘ │
│                     │
│ NAV                 │
│ [Dashboard][Emp*]   │
│                     │
│ Employee List       │
│ [+ Add Employee]    │
│                     │
│ FILTERS (Stacked)   │
│ ┌─────────────────┐ │
│ │ Search...       │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ All Departments │ │
│ └─────────────────┘ │
│ ┌─────────────────┐ │
│ │ All Roles       │ │
│ └─────────────────┘ │
│ [Reset]             │
│                     │
│ Total: 156 emp      │
│                     │
│ TABLE (H-Scroll)    │
│ ┌───────────────→ │
│ │ID│Name│Email..│  │
│ │1│John│john@..│  │
│ │2│Jane│jane@..│  │
│ └───────────────→ │
└─────────────────────┘
```

---

## COLOR REFERENCE

```
PRIMARY COLORS:
■ #2563eb  Primary Blue (Buttons, Links)
■ #1e40af  Primary Dark (Hover)
■ #64748b  Secondary Slate (Secondary Actions)
■ #10b981  Success Green (Confirmations)
■ #ef4444  Danger Red (Delete, Errors)
■ #f59e0b  Warning Amber (Warnings)

NEUTRAL COLORS:
□ #f8fafc  Background
□ #ffffff  Card/Modal Background
□ #1e293b  Text Primary
□ #64748b  Text Secondary
□ #e2e8f0  Borders/Dividers
```

---

## SPACING UNITS

```
 4px  ●     Tiny
 8px  ●●    Small
12px  ●●●   Medium-Small
16px  ●●●●  Medium
20px  ●●●●● Medium-Large
24px  ●●●●●● Large
32px  ●●●●●●●● Extra-Large
40px  ●●●●●●●●●● XXL
```

---

## COMPONENT SIZES

```
BUTTONS:
  Height: 40px (padding: 10px 20px)
  Border-radius: 6px
  Font-size: 14px

INPUTS:
  Height: 40px (padding: 10px 12px)
  Border-radius: 6px
  Font-size: 14px

CARDS:
  Padding: 24px
  Border-radius: 12px
  Border: 1px solid #e2e8f0

MODALS:
  Max-width: 600px (forms)
  Max-width: 400px (confirmations)
  Border-radius: 12px
```

---

## ICONS USED

```
👥 - Total Employees
💰 - Salary/Financial
🆕 - New/Recent
🏢 - Departments/Building
⚠  - Warning
✓  - Success/Confirmation
×  - Close/Cancel
▼  - Dropdown indicator
→  - Scroll/Navigation
```

---

**End of Wireframes**

*For interactive mockups, see: [UI-MOCKUP.html](UI-MOCKUP.html)*  
*For detailed design specs, see: [UI-DESIGN-GUIDE.md](UI-DESIGN-GUIDE.md)*
