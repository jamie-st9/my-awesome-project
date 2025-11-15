# Acceptance Criteria: SPEC-AUTH-001

## Test Scenarios

### Scenario 1: Successful Authentication

**Given**: A user exists in the system with email `user@example.com` and password `SecurePass123!`

**When**: The user submits a POST request to `/api/auth/login` with:
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Then**:
- The system SHALL return HTTP 200 OK
- The response SHALL contain a valid session token
- The response SHALL include token expiration time
- The response SHALL include user information (id, email)
- The system SHALL update the user's `last_login` timestamp
- The system SHALL log the successful authentication attempt
- The system SHALL create a session record in the database

**Test Data**:
- Email: `user@example.com`
- Password: `SecurePass123!`
- Expected token expiration: 24 hours from creation

---

### Scenario 2: Authentication with Invalid Password

**Given**: A user exists in the system with email `user@example.com` and password `SecurePass123!`

**When**: The user submits a POST request to `/api/auth/login` with:
```json
{
  "email": "user@example.com",
  "password": "WrongPassword"
}
```

**Then**:
- The system SHALL return HTTP 401 Unauthorized
- The response SHALL contain a generic error message: `"Invalid credentials"`
- The response SHALL NOT reveal whether the email or password is incorrect
- The system SHALL increment the `failed_login_attempts` counter
- The system SHALL log the failed authentication attempt with IP address
- The system SHALL NOT create a session

**Test Data**:
- Email: `user@example.com`
- Password: `WrongPassword`
- Expected error: `{"error": "Invalid credentials"}`

---

### Scenario 3: Authentication with Non-Existent Email

**Given**: No user exists with email `nonexistent@example.com`

**When**: The user submits a POST request to `/api/auth/login` with:
```json
{
  "email": "nonexistent@example.com",
  "password": "AnyPassword123!"
}
```

**Then**:
- The system SHALL return HTTP 401 Unauthorized
- The response SHALL contain a generic error message: `"Invalid credentials"`
- The response SHALL NOT reveal that the email does not exist
- The system SHALL log the failed authentication attempt
- The system SHALL NOT create a session

**Test Data**:
- Email: `nonexistent@example.com`
- Password: `AnyPassword123!`
- Expected error: `{"error": "Invalid credentials"}`

---

### Scenario 4: Account Locking After 3 Failed Attempts

**Given**: A user exists with email `user@example.com` and password `SecurePass123!`

**When**: 
1. User submits 3 consecutive failed login attempts with wrong password
2. User attempts a 4th login (even with correct password)

**Then**:
- After the 3rd failed attempt, the system SHALL lock the account
- The system SHALL set `account_locked_until` to 15 minutes from lock time
- The 4th attempt (even with correct password) SHALL return HTTP 423 Locked
- The response SHALL contain: `{"error": "Account temporarily locked", "locked_until": "2025-11-15T15:45:00Z"}`
- The system SHALL log the account lock event
- After 15 minutes, authentication SHALL be allowed again

**Test Data**:
- Email: `user@example.com`
- Failed attempts: 3
- Lock duration: 15 minutes
- Expected lock message: Account temporarily locked

---

### Scenario 5: Session Token Validation

**Given**: A user has successfully authenticated and received a session token

**When**: The user makes a GET request to `/api/auth/me` with:
```
Headers: Authorization: Bearer {valid_token}
```

**Then**:
- The system SHALL return HTTP 200 OK
- The response SHALL contain user information (id, email, last_login)
- The system SHALL validate the token exists and is not expired
- The system SHALL NOT return the password or password hash

**Test Data**:
- Valid token: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
- Expected response: `{"user": {"id": "uuid", "email": "user@example.com", "last_login": "2025-11-15T14:30:00Z"}}`

---

### Scenario 6: Expired Session Token

**Given**: A user has a session token that has expired

**When**: The user makes a GET request to `/api/auth/me` with:
```
Headers: Authorization: Bearer {expired_token}
```

**Then**:
- The system SHALL return HTTP 401 Unauthorized
- The response SHALL contain: `{"error": "Unauthorized"}`
- The system SHALL NOT return user information
- The system SHALL log the expired token access attempt

**Test Data**:
- Expired token: Token created more than 24 hours ago
- Expected error: `{"error": "Unauthorized"}`

---

### Scenario 7: Logout

**Given**: A user has an active session with a valid token

**When**: The user makes a POST request to `/api/auth/logout` with:
```
Headers: Authorization: Bearer {valid_token}
```

**Then**:
- The system SHALL return HTTP 200 OK
- The response SHALL contain: `{"message": "Logged out successfully"}`
- The system SHALL invalidate the session token
- Subsequent requests with the same token SHALL return 401 Unauthorized
- The system SHALL log the logout event

**Test Data**:
- Valid token: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
- Expected response: `{"message": "Logged out successfully"}`

---

### Scenario 8: Remember Me Feature

**Given**: A user exists with email `user@example.com` and password `SecurePass123!`

**When**: The user submits a POST request to `/api/auth/login` with:
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "remember_me": true
}
```

**Then**:
- The system SHALL return HTTP 200 OK with a session token
- The token SHALL expire after 30 days (not 24 hours)
- The session record SHALL have `is_persistent` set to `true`
- The token SHALL remain valid for 30 days

**Test Data**:
- Email: `user@example.com`
- Password: `SecurePass123!`
- Remember me: `true`
- Expected expiration: 30 days from creation

---

### Scenario 9: Invalid Email Format

**Given**: No specific user setup required

**When**: The user submits a POST request to `/api/auth/login` with:
```json
{
  "email": "invalid-email-format",
  "password": "AnyPassword123!"
}
```

**Then**:
- The system SHALL return HTTP 400 Bad Request
- The response SHALL contain email validation error
- The system SHALL NOT attempt database lookup
- The system SHALL NOT increment failed login attempts
- The system SHALL log the validation error

**Test Data**:
- Email: `invalid-email-format`
- Password: `AnyPassword123!`
- Expected error: `{"error": "Invalid email format"}`

---

### Scenario 10: Password Too Short

**Given**: A user attempts to register with a short password

**When**: The user submits a password less than 8 characters

**Then**:
- The system SHALL reject the password
- The system SHALL return validation error: `"Password must be at least 8 characters"`
- The system SHALL NOT create the user account
- The system SHALL NOT hash the password

**Test Data**:
- Password: `short`
- Expected error: `{"error": "Password must be at least 8 characters"}`

---

## Performance Acceptance Criteria

- Authentication response time SHALL be less than 500ms (p95)
- Password hashing SHALL complete within 200ms
- Session validation SHALL complete within 100ms
- Database queries SHALL use indexed fields

## Security Acceptance Criteria

- Passwords SHALL never appear in logs
- Passwords SHALL never be returned in API responses
- Session tokens SHALL be cryptographically secure
- All authentication endpoints SHALL use HTTPS in production
- Rate limiting SHALL prevent more than 5 login attempts per minute per IP

## Test Coverage Requirements

- Unit tests: Minimum 90% coverage for authentication logic
- Integration tests: All API endpoints covered
- Security tests: Password hashing, token generation, validation
- Performance tests: Response time benchmarks
- Edge case tests: All error scenarios covered


