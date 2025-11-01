# Weather Notification Program

A Python program that checks if it's going to rain today and sends push notifications to your phone at 15:00 daily.

## Features

- 🌤️ **Weather API Integration**: Uses WeatherAPI.com for reliable weather data
- 📱 **Push Notifications**: Sends notifications to your phone via Pushbullet
- ⏰ **Scheduled Checks**: Automatically runs daily at 15:00
- 🎯 **Rain Detection**: Analyzes weather conditions and precipitation probability
- 🔧 **Configurable**: Easy to customize location and notification settings

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Keys

#### Weather API (WeatherAPI.com)
1. Go to [WeatherAPI.com](https://www.weatherapi.com/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. The free tier allows 1 million calls/month (more than enough for daily checks)

#### Push Notifications (Pushbullet)
1. Go to [Pushbullet](https://www.pushbullet.com/)
2. Sign up for a free account
3. Install the Pushbullet app on your phone
4. Go to Settings → Account → Create Access Token
5. Copy your API key

### 3. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` with your actual API keys and location:
   ```bash
   WEATHER_API_KEY=your_actual_weather_api_key
   PUSHBULLET_API_KEY=your_actual_pushbullet_api_key
   CITY=YourCity
   COUNTRY_CODE=YourCountryCode
   ```

### 4. Test the Program

Run the program to test it:
```bash
python weather_notifier.py
```

The program will:
- Run an immediate weather check
- Schedule daily checks at 15:00
- Send notifications to your phone

## Usage

### Running the Program

```bash
python weather_notifier.py
```

### Running in Background

For production use, you can run it as a background service:

```bash
nohup python weather_notifier.py > weather.log 2>&1 &
```

### Using System Cron (Alternative)

If you prefer using system cron instead of the Python scheduler:

1. Create a simple script:
   ```bash
   echo '#!/bin/bash
   cd /path/to/your/project
   python weather_notifier.py --cron' > check_weather.sh
   chmod +x check_weather.sh
   ```

2. Add to crontab:
   ```bash
   crontab -e
   # Add this line:
   0 15 * * * /path/to/your/project/check_weather.sh
   ```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `WEATHER_API_KEY` | WeatherAPI.com API key | Required |
| `PUSHBULLET_API_KEY` | Pushbullet API key | Optional |
| `CITY` | Your city name | London |
| `COUNTRY_CODE` | Your country code | UK |

### Customizing Notification Time

Edit the `run_scheduler()` method in `weather_notifier.py`:
```python
schedule.every().day.at("15:00").do(self.check_weather_and_notify)
```

Change `"15:00"` to your preferred time (24-hour format).

## How It Works

1. **Weather Data**: Fetches daily forecast from WeatherAPI.com
2. **Rain Analysis**: Checks for rain conditions and precipitation probability
3. **Notification Logic**: Determines if rain is likely (>30% probability)
4. **Push Notification**: Sends formatted message to your phone
5. **Scheduling**: Runs automatically at 15:00 daily

## Troubleshooting

### Common Issues

1. **"WEATHER_API_KEY not found"**
   - Make sure you've created a `.env` file
   - Verify your API key is correct

2. **"Failed to send push notification"**
   - Check your Pushbullet API key
   - Ensure you have the Pushbullet app installed on your phone

3. **Weather data not accurate**
   - Verify your city and country code
   - Check if your location is supported by WeatherAPI.com

### Logs

The program outputs logs to console. For background running, check the log file:
```bash
tail -f weather.log
```

## Alternative Notification Methods

If you don't want to use Pushbullet, you can modify the `send_notification()` method to use:

- **Email**: Use `smtplib` to send email notifications
- **SMS**: Use services like Twilio
- **Discord/Slack**: Use webhooks
- **Desktop notifications**: Use `plyer` library

## License

This project is open source and available under the MIT License. 