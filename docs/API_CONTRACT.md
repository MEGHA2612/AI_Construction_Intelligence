# API Contract
## AI-Powered Multimodal Construction Management and Intelligence System

### 1. Purpose

This document defines the API endpoints and communication format used by different modules of the project.

The application uses a common FastAPI backend. Each team member develops their assigned module, and all modules communicate through predefined API endpoints.

### 2. Backend Details

- Backend Framework: FastAPI
- Programming Language: Python
- API Communication: HTTP
- Data Format: JSON
- API Testing: Swagger UI

### 3. Common API Response Format

All modules must follow the same response structure.

**Success Response:**

{
    "success": true,
    "message": "Operation completed successfully",
    "data": {}
}

**Failure Response:**

{
    "success": false,
    "message": "Invalid input or processing error",
    "data": null
}

### 4. API Endpoint Allocation

| Endpoint | Method | Responsibility | Assigned Member |
|---|---|---|---|
| /api/safety/analyze | POST | Construction Site Safety Monitoring | Member 2 |
| /api/crack/analyze | POST | Structural Crack Detection | Member 2 |
| /api/planning/estimate | POST | Construction Material and Cost Estimation | Member 3 |
| /api/planning/schedule | POST | Construction Project Planning | Member 3 |
| /api/valuation/estimate | POST | Real Estate Valuation | Member 3 |
| /api/assistant/chat | POST | Construction Chatbot | Member 4 |
| /api/assistant/advisory | POST | Daily Site and Weather Advisory | Member 4 |

### 5. General API Rules

1. All endpoints must use the common FastAPI backend.
2. All request and response data must follow JSON format, except uploaded files such as images.
3. All successful responses must contain success, message and data fields.
4. All error responses must follow the common failure response format.
5. Each member must test their endpoint before integration.
6. Do not create separate backend applications for individual modules.

### 6. Construction Site Safety Monitoring

**Assigned to:** Member 2

**Endpoint:** `/api/safety/analyze`

**Method:** POST

**Purpose:** Analyze a construction site image to identify possible safety hazards and PPE violations.

**Input:**
- Construction site image (uploaded file)

**Expected Output:**

{
    "success": true,
    "message": "Safety analysis completed",
    "data": {
        "hazards_detected": [],
        "ppe_violations": [],
        "safety_status": "Safe",
        "recommendations": []
    }
}

### 7. Structural Crack Detection and Assessment

**Assigned to:** Member 2

**Endpoint:** `/api/crack/analyze`

**Method:** POST

**Purpose:** Analyze an uploaded structural image to identify visible cracks and estimate their severity.

**Input:**
- Building or structural image (uploaded file)

**Expected Output:**

{
    "success": true,
    "message": "Crack analysis completed",
    "data": {
        "crack_detected": true,
        "severity": "Moderate",
        "observations": [],
        "recommendations": []
    }
}

### 8. Construction Material and Cost Estimation

**Assigned to:** Member 3

**Endpoint:** `/api/planning/estimate`

**Method:** POST

**Purpose:** Estimate construction material requirements and approximate project cost based on user-provided project details.

**Input:**
- Plot or construction area
- Number of floors
- Construction type
- Material preferences (optional)

**Expected Output:**

{
    "success": true,
    "message": "Cost estimation completed",
    "data": {
        "estimated_materials": {},
        "estimated_cost": 0,
        "currency": "INR",
        "cost_breakdown": {}
    }
}

### 9. Construction Project Planning and Scheduling

**Assigned to:** Member 3

**Endpoint:** `/api/planning/schedule`

**Method:** POST

**Purpose:** Generate a basic construction activity schedule based on project details and estimated task durations.

**Input:**
- Project name
- Construction type
- Project start date
- Number of floors
- Expected project duration (optional)

**Expected Output:**

{
    "success": true,
    "message": "Project schedule generated",
    "data": {
        "tasks": [],
        "start_date": "",
        "estimated_completion_date": "",
        "total_duration_days": 0
    }
}

### 10. Real Estate Valuation

**Assigned to:** Member 3

**Endpoint:** `/api/valuation/estimate`

**Method:** POST

**Purpose:** Estimate the approximate market value of a property using its location, area and other property details.

**Input:**
- Property location
- Property area (square feet)
- Number of bedrooms
- Property type
- Property age (optional)

**Expected Output:**

{
    "success": true,
    "message": "Property valuation completed",
    "data": {
        "estimated_value": 0,
        "currency": "INR",
        "price_per_sqft": 0,
        "valuation_factors": []
    }
}

### 11. Construction Chatbot

**Assigned to:** Member 4

**Endpoint:** `/api/assistant/chat`

**Method:** POST

**Purpose:** Answer user questions related to construction, safety, materials, planning and project management.

**Input:**
- User message
- Conversation history (optional)

**Expected Output:**

{
    "success": true,
    "message": "Response generated",
    "data": {
        "reply": "",
        "related_suggestions": []
    }
}

### 12. Daily Site and Weather Advisory

**Assigned to:** Member 4

**Endpoint:** `/api/assistant/advisory`

**Method:** POST

**Purpose:** Provide daily construction site recommendations based on weather conditions and site-related information.

**Input:**
- Construction site location
- Weather information (if available)
- Current site activity

**Expected Output:**

{
    "success": true,
    "message": "Daily advisory generated",
    "data": {
        "weather_summary": "",
        "site_recommendations": [],
        "safety_alerts": []
    }
}