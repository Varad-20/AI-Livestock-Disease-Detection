# 📖 Documentation Index

Complete guide to the Livestock Disease Detection project files and resources.

---

## 🚀 Getting Started (Start Here!)

**First Time?** → Read this section in order:

1. **[README.md](README.md)** (10 min read)
   - Project overview
   - Feature list
   - Quick installation
   - Basic usage
   - API reference

2. **[SETUP_GUIDE.md](SETUP_GUIDE.md)** (5 min read)
   - 3-minute quick start
   - Project architecture
   - Common customizations
   - Troubleshooting

3. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** (5 min read)
   - Complete file descriptions
   - Feature breakdown
   - Performance metrics
   - Deployment options

4. **[ARCHITECTURE.md](ARCHITECTURE.md)** (10 min read)
   - System architecture
   - Data flow diagrams
   - Component interaction
   - Technical deep-dive

---

## 📁 Project Structure

```
livestock-disease-detection/
│
├── 📄 Core Application Files
│   ├── app.py                    ← Flask backend (START HERE)
│   ├── requirements.txt          ← Python dependencies
│   └── generate_data.py          ← Data generation utility
│
├── 🎨 Frontend Files
│   ├── templates/
│   │   └── index.html           ← Interactive dashboard
│   └── static/
│       └── style.css            ← Professional styling
│
├── 📊 Data Files
│   └── data/
│       └── sensor_data.csv      ← Sample sensor data (50 animals)
│
├── 🤖 Models Directory
│   └── models/                  ← Auto-generated ML models
│       ├── isolation_forest_model.pkl
│       └── scaler.pkl
│
├── 📚 Documentation
│   ├── README.md               ← Main documentation
│   ├── SETUP_GUIDE.md          ← Quick reference
│   ├── PROJECT_SUMMARY.md      ← File descriptions
│   ├── ARCHITECTURE.md         ← Technical details
│   └── INDEX.md               ← This file!
│
└── 🔧 Utility Scripts
    ├── run.bat                ← Windows startup
    └── run.sh                 ← Mac/Linux startup
```

---

## 📝 File Guide

### Application Files

#### [app.py](app.py) - Backend Server
**Size:** 464 lines | **Language:** Python

**What it does:**
- Runs Flask web server on port 5000
- Loads sensor data from CSV
- Calculates health index for each animal
- Trains Isolation Forest ML model
- Serves 4 API endpoints
- Renders dashboard HTML

**Key Components:**
- `calculate_health_index(row)` - Health score calculation
- `load_data()` - CSV loading
- `train_model()` - ML model training
- API routes: `/`, `/api/animals`, `/api/animal/<id>`, `/api/statistics`

**How to Use:**
```bash
python app.py
```
Then visit: http://localhost:5000/

**Edit for:**
- Changing health index weights
- Adjusting anomaly threshold
- Adding new features
- Customizing API responses

---

#### [requirements.txt](requirements.txt)
**Size:** 5 lines | **Type:** Configuration

**Contains:**
- Flask 2.3.2 (web framework)
- pandas 2.0.3 (data processing)
- numpy 1.24.3 (numerical operations)
- scikit-learn 1.3.0 (ML library)
- Werkzeug 2.3.6 (utilities)

**Installation:**
```bash
pip install -r requirements.txt
```

---

#### [generate_data.py](generate_data.py)
**Size:** 130 lines | **Language:** Python

**What it does:**
- Generates synthetic sensor data
- Creates CSV file with animal readings
- Simulates normal and abnormal animals
- Outputs statistics summary

**How to Use:**
```bash
python generate_data.py
```

**Edit for:**
- Creating more animals
- Adjusting sensor ranges
- Changing abnormal rate
- Custom data generation

---

### Frontend Files

#### [templates/index.html](templates/index.html)
**Size:** 380 lines | **Language:** HTML + JavaScript

**What it does:**
- Main interactive dashboard
- Fetches data from API
- Displays animals table
- Shows statistics cards
- Manages alerts and modals
- Auto-refreshes every 10 seconds

**Features:**
- ✅ Responsive Bootstrap 5 design
- ✅ Real-time data updates
- ✅ Search and filter functionality
- ✅ Color-coded health indicators
- ✅ Detail modal for each animal
- ✅ Auto-refresh mechanism

**Customize:**
- Change refresh interval: Line 450
- Modify color thresholds: Line ~350
- Add new API endpoints: Line ~200

---

#### [static/style.css](static/style.css)
**Size:** 400 lines | **Language:** CSS3

**What it does:**
- Professional styling for dashboard
- Responsive design for mobile/tablet
- Color scheme and animations
- Print-friendly styles
- Accessibility features

**Features:**
- ✅ Gradient cards with animations
- ✅ Pulsing heartbeat effect
- ✅ Color-coded badges
- ✅ Mobile-responsive layout
- ✅ Smooth transitions
- ✅ Print styles

**Customize:**
- Color scheme: `:root` variables (lines 1-10)
- Animations: `@keyframes` section (line ~150)
- Responsive breakpoints: `@media` queries (line ~400)

---

### Data Files

#### [data/sensor_data.csv](data/sensor_data.csv)
**Size:** 250 rows (50 animals × 5 readings each)

**Format:**
```csv
animal_id,heart_rate,temperature,movement,timestamp
COW001,82,38.2,45,2025-01-19 08:00:00
```

**Columns:**
- `animal_id` - Unique identifier (COW001-COW050)
- `heart_rate` - Beats per minute (60-120)
- `temperature` - Celsius (37-40.5)
- `movement` - Steps per minute (15-70)
- `timestamp` - Recording time

**Data Characteristics:**
- ~94% normal animals
- ~6% abnormal animals (high HR, high temp, low movement)
- Realistic IoT sensor data
- Ready for ML model training

**To Regenerate:**
```bash
python generate_data.py
```

---

### Documentation Files

#### [README.md](README.md) - Main Documentation
**Size:** 600+ lines

**Sections:**
1. Project overview (what, why, how)
2. Feature highlights
3. Installation guide
4. Health Index formula
5. File descriptions
6. Using the dashboard
7. API endpoints reference
8. ML model details
9. Customization guide
10. Deployment options
11. Troubleshooting

**Best for:**
- Understanding project purpose
- Learning about features
- Integration examples
- Troubleshooting issues

---

#### [SETUP_GUIDE.md](SETUP_GUIDE.md) - Quick Reference
**Size:** 200+ lines

**Sections:**
1. Quick start (3 minutes)
2. Project overview
3. File explanations
4. Architecture diagram
5. Key formulas
6. API reference with curl examples
7. Customization recipes
8. Troubleshooting Q&A
9. Performance specs
10. Learning outcomes

**Best for:**
- Quick setup
- API reference
- Code examples
- Common customizations

---

#### [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Complete Overview
**Size:** 500+ lines

**Sections:**
1. Delivery checklist
2. Detailed file descriptions
3. Quick start
4. ML pipeline overview
5. Dashboard features
6. API endpoints
7. Performance metrics
8. Customization options
9. Project statistics
10. Learning outcomes

**Best for:**
- Understanding every component
- Project statistics
- Deployment planning
- Comprehensive reference

---

#### [ARCHITECTURE.md](ARCHITECTURE.md) - Technical Details
**Size:** 400+ lines

**Sections:**
1. System architecture diagram
2. Data flow pipeline
3. Component interaction
4. Dashboard update cycle
5. Health index calculation example
6. Model training process
7. API response structure
8. File dependencies
9. Deployment architecture
10. Performance optimization

**Best for:**
- Understanding system design
- Data flow explanation
- Technical deep-dive
- Architecture decisions

---

### Utility Scripts

#### [run.bat](run.bat) - Windows Startup
**Language:** Batch Script

**What it does:**
- Checks Python installation
- Verifies dependencies
- Creates required directories
- Starts Flask server

**How to Use:**
1. Double-click `run.bat` in File Explorer
2. OR from command prompt:
```bash
run.bat
```

---

#### [run.sh](run.sh) - Mac/Linux Startup
**Language:** Bash Script

**What it does:**
- Same as run.bat for Unix systems
- Checks Python 3 installation
- Sets up directories
- Launches application

**How to Use:**
```bash
chmod +x run.sh
./run.sh
```

---

## 🎯 Quick Navigation

### I want to...

**🚀 Run the application**
→ See [SETUP_GUIDE.md](SETUP_GUIDE.md) "Quick Start"

**📊 View the dashboard**
→ See [README.md](README.md) "Using the Dashboard"

**🔧 Modify the code**
→ See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) "File Descriptions"

**🤖 Understand the ML model**
→ See [README.md](README.md) "Machine Learning Model"

**🔌 Integrate with other systems**
→ See [SETUP_GUIDE.md](SETUP_GUIDE.md) "API Reference"

**📈 Customize health index**
→ See [SETUP_GUIDE.md](SETUP_GUIDE.md) "Customization"

**🌍 Deploy to production**
→ See [README.md](README.md) "Deployment Options"

**🐛 Fix an error**
→ See [README.md](README.md) "Troubleshooting"

**🏗️ Understand system design**
→ See [ARCHITECTURE.md](ARCHITECTURE.md)

**📚 Learn the technologies**
→ See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) "Technologies Used"

---

## 📚 Documentation Map

```
                         You Are Here
                             ↓
                      [INDEX.md] ← Start
                             ↓
                    ┌─────────┴─────────┐
                    ↓                   ↓
            QUICK START?         NEED DETAILS?
                    ↓                   ↓
            SETUP_GUIDE.md       README.md
                    ↓                   ↓
              (5 min)          (10-15 min)
                    ↓                   ↓
                READY?           WANT DEEP DIVE?
                    ↓                   ↓
              [START APP]        ARCHITECTURE.md
                                 PROJECT_SUMMARY.md
                                       ↓
                                  (20+ min read)
```

---

## ✅ Reading Recommendations

### For Quick Start (15 minutes)
1. This file (INDEX.md) - 5 min
2. SETUP_GUIDE.md - 5 min
3. Run application - 5 min

### For Complete Understanding (45 minutes)
1. README.md - 15 min
2. PROJECT_SUMMARY.md - 15 min
3. ARCHITECTURE.md - 15 min

### For Development (60+ minutes)
1. All above (45 min)
2. Deep-dive code review
3. Hands-on customization
4. Deployment practice

---

## 🎓 Learning Path

### Beginner
1. Read README.md "Project Overview"
2. Run application with `run.bat` or `run.sh`
3. Explore dashboard
4. Read SETUP_GUIDE.md "API Reference"

### Intermediate
1. Review app.py code structure
2. Understand health_index calculation
3. Customize weights in app.py
4. Generate new data with generate_data.py

### Advanced
1. Study ARCHITECTURE.md completely
2. Implement new features
3. Deploy to cloud
4. Integrate with real sensors

---

## 📞 Quick Reference

**Documentation Files:**
- Main docs: [README.md](README.md)
- Setup guide: [SETUP_GUIDE.md](SETUP_GUIDE.md)
- Summary: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)

**Code Files:**
- Backend: [app.py](app.py)
- Frontend: [templates/index.html](templates/index.html)
- Styling: [static/style.css](static/style.css)
- Utilities: [generate_data.py](generate_data.py)

**Config Files:**
- Dependencies: [requirements.txt](requirements.txt)
- Windows: [run.bat](run.bat)
- Unix: [run.sh](run.sh)

**Data:**
- Samples: [data/sensor_data.csv](data/sensor_data.csv)

---

## 🚀 Next Steps

1. **Choose your starting point** (above)
2. **Read recommended documentation**
3. **Install dependencies:** `pip install -r requirements.txt`
4. **Run application:** `python app.py`
5. **Visit dashboard:** http://localhost:5000/
6. **Explore features**
7. **Customize as needed**
8. **Deploy when ready**

---

## 💡 Pro Tips

- 💻 Run `python app.py` to start - it handles model training automatically
- 🔄 Dashboard auto-refreshes every 10 seconds
- 🔍 Use search box to find specific animals
- 📱 Dashboard is fully responsive (try on phone!)
- 🎨 Customize colors in `style.css` :root section
- ⚙️ Adjust ML model in `app.py` line 81
- 📊 Generate new data: `python generate_data.py`
- 🐛 Check browser console (F12) for errors

---

## 📊 File Statistics

| File | Type | Lines | Purpose |
|------|------|-------|---------|
| app.py | Python | 464 | Flask backend |
| index.html | HTML/JS | 380 | Dashboard UI |
| style.css | CSS | 400 | Styling |
| README.md | Markdown | 600+ | Documentation |
| SETUP_GUIDE.md | Markdown | 200+ | Quick ref |
| PROJECT_SUMMARY.md | Markdown | 500+ | Overview |
| ARCHITECTURE.md | Markdown | 400+ | Tech details |
| generate_data.py | Python | 130 | Data util |
| requirements.txt | Config | 5 | Dependencies |
| sensor_data.csv | CSV | 250 | Sample data |

**Total:** 1,200+ lines of code + 2,000+ lines of documentation

---

## 🎉 You're Ready!

Everything you need is in this directory. Pick a documentation file above and start exploring!

**Recommendation:** Start with [SETUP_GUIDE.md](SETUP_GUIDE.md) for a quick 5-minute intro.

---

**Project Status:** ✅ Complete & Production Ready
**Last Updated:** January 19, 2025
**License:** MIT (Free to use)

**Happy coding! 🐄✨**
