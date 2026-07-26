# HomeAdvisor AI API Documentation

---

## Authentication

### Register

POST /register

Form Data

- name
- email
- password

---

### Login

POST /login

Form Data

- email
- password

---

## Prediction

POST /api/predict

Request

```json
{
    "OverallQual":7,
    "GrLivArea":1710,
    "GarageCars":2,
    "GarageArea":548,
    "TotalBsmtSF":856,
    "LotArea":8450,
    "YearBuilt":2003,
    "FullBath":2,
    "TotRmsAbvGrd":8
}
```

Response

```json
{
    "prediction_id":12,
    "predicted_price":208500,
    "confidence":95.3
}
```

---

## Dashboard

GET /api/v1/dashboard

---

GET /api/v1/price-history

---

GET /api/v1/confidence

---

## Chat

POST /api/chat

---

## Profile

GET /api/profile

---

## Activity

GET /api/activity

---

## Notifications

GET /api/notifications

---

## Export

GET /api/export/json

GET /api/export/csv

---

## Saved Properties

POST /api/save-property/<prediction_id>

GET /api/saved-properties

DELETE /api/delete-saved/<saved_id>

---

## Prediction Details

GET /api/prediction/<prediction_id>

---

## What If Analysis

POST /api/what-if

---

## Report

POST /report