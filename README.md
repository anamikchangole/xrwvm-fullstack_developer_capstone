# Cars Dealership - Full-Stack Developer Capstone

A responsive full-stack web application for **Best Cars Dealership**, a national car retailer in the United States. The platform allows customers to browse dealership branches across U.S. states, register and log in to their accounts, view customer reviews with automated sentiment analysis, and submit new dealership reviews.

## Architecture & Technologies

- **Frontend**: HTML5, CSS3, Bootstrap 5, React (`server/frontend`)
- **Backend Web Framework**: Django (`server/djangoproj`, `server/djangoapp`) with SQLite for user authentication and Car Make/Model inventory
- **Dealership & Reviews API**: Node.js + Express + Mongoose + MongoDB (`server/database`)
- **Sentiment Analysis Microservice**: Python Flask + NLTK VADER (`server/djangoapp/microservices`)
- **Containerization & Deployment**: Docker, Kubernetes, IBM Cloud Code Engine, GitHub Actions CI/CD

## Key Features

- Static informational pages (`Home`, `About Us`, `Contact Us`)
- User authentication (Register, Login, Logout) with Django auth and React modals
- Dealership directory with dynamic filtering by U.S. state
- Dealer detail view displaying customer reviews with positive/neutral/negative sentiment badges
- Authenticated review submission with car make, model, year, and purchase date
- Django Admin interface for managing `CarMake` and `CarModel` records
