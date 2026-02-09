# 🎵 ATLAS Music School - Teacher Directory App

A Streamlit web application for browsing ATLAS Music School's teacher availability, instruments offered, and scheduling information.

## Features

- 🔍 **Find Teachers by Instrument** - Search for available teachers for any instrument
- 👥 **Teacher Directory** - Browse all teachers and their specialties
- 📅 **Scheduling Information** - View availability and important notes
- 📥 **Export Data** - Download the complete teacher directory as CSV

## Quick Start

### Prerequisites

- Python 3.9+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/atlas-music-school.git
cd atlas-music-school
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Project Structure

```
atlas-music-school/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore file
├── README.md                       # This file
├── Copy of ! ! ALTAS.xlsx          # Data spreadsheet (Excel)
└── .github/
    └── workflows/
        └── deploy.yml              # GitHub Actions deployment config
```

## Data Format

The application reads from an Excel spreadsheet with two sheets:

### Sheet 1: "Data"
- **Instrument**: Name of the instrument/class
- **Teachers**: Comma-separated list of available teachers
- **Detalles / Especialidades**: Details and specialties

### Sheet 2: "calculadora de PROFES"
- Teacher availability schedule by day of week
- Minimum student requirements for group classes
- Vacation and absence information

## Deployment

### Deploy to Streamlit Cloud (Recommended)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app" and select your repository
5. Configure the app path: `app.py`
6. Deploy!

### Deploy to Heroku

```bash
# Install Heroku CLI
# Then:
heroku login
heroku create your-app-name
git push heroku main
```

### Docker Deployment

```bash
docker build -t atlas-music .
docker run -p 8501:8501 atlas-music
```

## Configuration

Create a `.streamlit/config.toml` file for custom settings:

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[server]
port = 8501
```

## Usage

1. **Find Teachers by Instrument**
   - Select an instrument from the dropdown
   - See all available teachers
   - View specialties and details

2. **Search Teachers**
   - Use the search box in Teacher Directory
   - View all classes/instruments taught by that teacher

3. **Export Data**
   - Download the complete directory as CSV
   - Use for scheduling and planning

## Technologies Used

- **Streamlit** - Web app framework
- **Pandas** - Data processing
- **Openpyxl** - Excel file handling
- **Python 3.9+** - Programming language

## Data Sources

Data is sourced from the ATLAS Music School Excel spreadsheet:
- `Copy of ! ! ALTAS.xlsx` - Main data file with teacher information

## License

This project is for ATLAS Music School internal use.

## Support

For issues or feature requests:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Include any error messages or screenshots

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Authors

- Created for ATLAS Music School
- Last updated: February 2026

## Acknowledgments

- ATLAS Music School team
- All contributing teachers
- Streamlit for the amazing framework

---

**Want to run this locally?** Just clone, install dependencies, and run `streamlit run app.py`! 🎵
