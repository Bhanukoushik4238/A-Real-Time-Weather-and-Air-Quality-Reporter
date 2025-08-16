# A Real-Time Weather and Air Quality Reporter
#### Video Demo: <https://youtu.be/O2iiLKLzMxI>
## My Inspiration for the Project
My inspiration for these project came from a wish to create a pratical tool that would solve a simple, everyday problem for myself. I frequently check the weather and the Air Quality Index(AQI) that is equally important part of my day to day information. I observed that to check a weather details i need to use browser or phone and open app or website that gives the information and so i got the idea that why not will have a CLI that fetches me weather details of any location by one command. As i'm a computer science student and work with CLI to run the applications and code so i want to sort out or solve these issue using CLI that fetches me and give te weather report without switching tabs or distract from my work.

This presented a perfect opportunity to apply what I've learned in CS50's Introduction to Python course and to ackle a new, essential skill: working with APIs.I wanted to move beyond basic Python scripts and learn how to make my programs interact with live, real-world data from the internet. The good developer always think how the things are working in pc and internet and many more like he/she always think How,What,Why.This project was the ideal Opportunity to learn and implement the differnt libeary such as "requests","sys","pytest". These project also give me the knowledge about how "requests" library, handle API authentication, and parse JSON data from multiple sources.
I known these is not that much great idead but it improves my knowledge and skills to deploy the real world problems.

## What Exactly is My Project?
A Real-Time Weather and Air Quality Reporter is application that provides a concise, up-to-the-minute report on the weather, air quality geographic coordinates for any location in the world.The program works by taking a location from the user as a command-line argument. It then makes two separate API calls: first, it queries the "wttr.in" service to get the current weather conditions and, crucially, the precise latitude and longitude of the location. Second, it uses these coordinates to query the World Air Quality Index "(WAQI) API", which requires a unique API key for authentication, to get the local AQI value. Finally, the program parses the data from both sources, combines it, and presents a clean, formatted report directly in the user's terminal.

## Files Used in the Project
1. Project.py
. main(): This function cordinates the entire program. It handles user input from the command line, calls the other functions in the correct order, and manages any errors that might occur, such as network issues or an invalid location.
.get_weather_data(): This function is responsible for making the first API call to "wttr.in" to fetch the weather data and coordinates of the speicfic location.
.get_aqi_data(): This function takes the latitude and longitude from the first call and uses them to make the second API call to the "WAQI service" to get the air quality index data.
.parse_weather_data() & parse_aqi_data(): These two functions are responsible for filtering through the raw JSON data returned by the APIs and extracting only the specific pieces of information needed for the report.
.format_output(): This function takes the clean, parsed data and arranges it into the final, user-friendly string that gets printed on command line interface(CLI) means terminal

2. test_project.py
.This file contains the automated tests for the project, written for the pytest framework. It includes three distinct tests that verify the core logic of the "parse_weather_data", "parse_aqi_data", and "format_output" functions to ensure they behave as expected nothing but it's the way where it checks that core logic of application is fetching data accurately and showing it on CLI or not.

3. requirements.txt
.This file lists the external Python libraries that the project depends on. For this project, it includes "requests" for making HTTP calls and "pytest" for running the tests.

4. README.md
.This file, which provides the complete documentation for the project, explaining its purpose, functionality, and how to use it.

## Challenges
# Handling Ambiguous Locations
Initially, the program only accepted a single word for the location. I quickly discovered a problem when I searched for "Koti," a neighborhood location in Hyderabad, and the program returned the weather for a city in Japan. This was because the API was making its best guess without enough information.

My solution was to modify the program to accept multiple command-line arguments (e.g., "Koti, Hyderabad, India") and join them into a single, more specific query string. This significantly improved the accuracy of the location lookup.

# Integrating Two APIs
A key challenge was making the two API calls work together. The second call (for AQI) is entirely dependent on the data from the first call (for coordinates). I had to structure the main function carefully to ensure that the latitude and longitude were successfully extracted from the first function call before attempting to make the second request and gave latitude and longitude as one of the parameter in second function.

## Any Impact Due to the Project?

If you ask me, i say a strong yes absolutely. I now use this tool daily. It has genuinely made my workflow more efficient, as I can get a quick weather and AQI check without ever leaving my terminal. More importantly, building this project has given me a solid, practical understanding of how to work with APIs and differnt libearies in python, which has improved my confidence as a programmer. It has transformed a theoretical concept into a real skill that I can apply to future projects.

## Future Goals for the Project
Everything seems to good but i have a few ideas for future improvements that improves its accuracy and features of the application. My main goal would be to make it more accessible by creating a simple graphical user interface (GUI) using a library "PyQt". I would also like to add more features, such as a 3-day forecast, and getting even more accurate coordinates of the specific location with accurate weather data and wrap as the application so that it can be easily installed and run as a standalone command on any system.