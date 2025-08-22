# 🏅 Olympic Data Analyzer

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=Streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white)

A comprehensive data analysis dashboard built with Streamlit for exploring and visualizing 120 years of Olympic history data. The application provides interactive visualizations and detailed statistics about Olympic games, athletes, and country performances.

## 🌟 Features

### 🏆 Medal Tally
- View medal counts by country and year
- Filter by specific Olympic years or countries
- Detailed breakdown of gold, silver, and bronze medals

### 📊 Overall Analysis
- Key statistics about Olympic editions, sports, and athletes
- Participation trends over time
- Top sports and events analysis
- Age distribution of athletes

### 🌍 Country Analysis
- Country-specific performance metrics
- Medal trends over the years
- Top sports and athletes by country
- Historical performance visualization

### 🏃 Athlete Analysis
- Age distribution by medal type
- Height vs. Weight analysis by sport
- Interactive visualizations with Plotly
- Performance metrics across different sports

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### Fork and Clone the Repository

1. **Fork the repository**
   - Click the 'Fork' button at the top-right of the [repository page](https://github.com/piyush118-b/Olympic-Data-Analyzer)
   - This will create a copy of the repository in your GitHub account

2. **Clone your forked repository**
   ```bash
   git clone https://github.com/your-username/Olympic-Data-Analyzer.git
   cd Olympic-Data-Analyzer
   ```

3. **Add upstream repository**
   ```bash
   git remote add upstream https://github.com/piyush118-b/Olympic-Data-Analyzer.git
   ```

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/olympics-data-analyzer.git
   cd olympics-data-analyzer
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run client.py
   ```

5. **Open in browser**
   The application will be available at `http://localhost:8501`

## 🛠️ Project Structure

```
olympics-data-analyzer/
├── client.py          # Main Streamlit application
├── app.py             # Data processing and analysis functions
├── main.py            # Data loading and preprocessing
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```

## 📊 Data Source

The application uses historical Olympic data containing information about:
- Athletes (name, age, height, weight, etc.)
- Events and sports
- Medal information
- Country and NOC (National Olympic Committee) codes

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Data sourced from historical Olympic records
- Built with Streamlit and other amazing open-source libraries
- Inspired by sports analytics and data visualization# Olympic-Data-Analyzer
