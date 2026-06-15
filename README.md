# Real Estate Property Management System

A database-driven web application designed to manage real estate property listings, facilitate property discovery, and provide an intuitive platform for buyers, sellers, and administrators.

The project was developed as part of a Database Systems project and focuses on database design, property management workflows, search functionality, and user interaction.

---

## Project Overview

The system enables:

* Property listing management
* Property search and filtering
* Property detail visualization
* User management
* Administrative controls
* Location-based property discovery

The application demonstrates the complete lifecycle of designing and implementing a database-backed real estate platform.

---

## Features

### User Management

* Buyer registration and login
* Seller registration and login
* Role-based access control
* User profile management

### Property Listings

* Create new property listings
* Update existing listings
* Delete listings
* Mark properties as sold
* Upload property details and images

### Search & Filtering

* Search properties by location
* Filter properties by:

  * Price
  * Property type
  * Area
  * Availability

### Property Details

* Property specifications
* Price information
* Seller details
* Property images
* Location visualization

### Administration

* User management
* Property moderation
* Transaction monitoring
* Reporting and analytics

---

## System Architecture

```text
Users
 │
 ├── Buyers
 ├── Sellers
 └── Admins
      │
      ▼
Frontend Interface
      │
      ▼
Application Layer
      │
      ▼
Database Layer
      │
      ├── Users
      ├── Properties
      ├── Transactions
      └── Reviews
```

---

## Database Design

### Users Table

| Column    | Description            |
| --------- | ---------------------- |
| user_id   | Unique user identifier |
| name      | User name              |
| email     | User email             |
| phone     | Contact number         |
| password  | User password          |
| user_type | Buyer / Seller / Admin |

### Properties Table

| Column      | Description                |
| ----------- | -------------------------- |
| property_id | Unique property identifier |
| title       | Property title             |
| price       | Property price             |
| location    | Property location          |
| type        | Residential / Commercial   |
| area        | Property area              |
| status      | Available / Sold           |
| seller_id   | Linked seller              |

### Transactions Table

| Column         | Description             |
| -------------- | ----------------------- |
| transaction_id | Transaction identifier  |
| property_id    | Linked property         |
| buyer_id       | Linked buyer            |
| price          | Final transaction price |
| date           | Transaction date        |

### Reviews Table

| Column      | Description       |
| ----------- | ----------------- |
| review_id   | Review identifier |
| property_id | Linked property   |
| user_id     | Linked user       |
| rating      | Rating            |
| comments    | User feedback     |

---

## Core Workflow

### Buyer Flow

1. Register/Login
2. Browse available properties
3. Apply search filters
4. View property details
5. Save preferred properties
6. Contact seller

### Seller Flow

1. Register/Login
2. Create property listings
3. Manage existing listings
4. Update property information
5. Mark properties as sold

### Admin Flow

1. Monitor users
2. Manage listings
3. Review transactions
4. Generate reports

---

## Key Pages

### Homepage

* Property listings
* Search functionality
* Filter controls

### Property Details

* Property information
* Images
* Seller details
* Location map

### User Dashboard

* Saved properties
* Property management
* Transaction history

### Admin Dashboard

* User management
* Listing moderation
* Reporting tools

---

## Technologies Used

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* SQL Database
* SQLite / MySQL

### APIs

* Google Maps API

### Deployment

* GitHub Pages
* Cloud Hosting Platforms

---

## Sample SQL Query

```sql
SELECT *
FROM properties
WHERE type = 'Residential'
AND price <= 150000;
```

---

## Future Enhancements

* Real-time messaging between buyers and sellers
* AI-powered property recommendations
* Advanced analytics dashboards
* Property price trend analysis
* Multi-language support
* Cloud deployment

---

## Learning Outcomes

This project demonstrates:

* Relational database design
* SQL schema development
* Entity relationship modeling
* Frontend-backend integration
* API integration
* Web application architecture
* Real estate domain modeling

---

## Author

**Divyansh Gupta**

GitHub: https://github.com/Divyansh-Gupta-1407
