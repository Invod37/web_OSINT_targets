# OSINT Targets Catalog

## Фронтенд репозиторій: https://github.com/Invod37/osint-frontend

## Project description
**OSINT Targets Catalog** is a REST API service designed for storing and managing OSINT targets such as emails, domains, usernames, and social media accounts.  
The application allows users to create, update, delete, and view targets.  
The API communicates using JSON and supports keyword search and filtering by target type.

---

## Main features
- **Targets list page**
  - Displays all collected targets (emails, domains, usernames, social accounts).
  - Includes search by keyword and filters by type (email, domain, username, social).

- **Target detail page**
  - Shows full information about a specific target: type, value, creation date, and source.

- **Data management**
  - Users can add new targets, edit existing ones, and delete unnecessary records.

- **User accounts**
  - Registration and login functionality.
  - For authorized users there is a profile page with:
    - History of added targets.
    - Ability to edit personal data.

- **Future extensions**
  - Tags (e.g., phishing, leak, darkweb) to categorize targets.
  - Risk scoring to prioritize targets.

- **About page**
  - Contains project description and contact information.

---

## API Endpoints

### `GET /targets`
**Description:** Retrieve a list of all targets.  
**Response 200 OK:**
```json
[
  {
    "id": 1,
    "type": "email",
    "value": "user@mail.com",
    "created_at": "2025-09-29T14:10:00Z"
  }
]
```

### `POST /targets`
**Description:** Create a new target.  
**Request body:**
```json
{
  "type": "domain",
  "value": "example.com"
}
```
**Response 201 Created:**
```json
{
  "id": 2,
  "type": "domain",
  "value": "example.com",
  "created_at": "2025-09-29T15:00:00Z"
}
```
**Headers:**
Location: /targets/2


### `GET /targets/{id}`
**Description:** Get detailed information about one target.
**Response 200 OK:**
```json
{
  "id": 2,
  "type": "domain",
  "value": "example.com",
  "created_at": "2025-09-29T15:00:00Z"
}
```
**Response 404 Not Found:**
```json
{
  "error": {
    "code": "404",
    "message": "Target not found"
  }
}
```

### `PATCH /targets/{id}`
**Description:** Partially update a target.
**Request body:**
```json
{
  "value": "updated.com"
}
```
**Response 200 OK:**
```json
{
  "id": 2,
  "type": "domain",
  "value": "updated.com",
  "created_at": "2025-09-29T15:00:00Z"
}
```

### `DELETE /targets/{id}`
**Description:** Delete a target.
**Response 204 No Content**

---

## Database Schema

![Схема](https://github.com/user-attachments/assets/c310201c-912e-4379-8186-ffadc46a649b)
