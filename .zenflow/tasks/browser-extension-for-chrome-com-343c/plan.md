# Spec and build

## Configuration
- **Artifacts Path**: {@artifacts_path} → `.zenflow/tasks/{task_id}`

---

## Agent Instructions

Ask the user questions when anything is unclear or needs their input. This includes:
- Ambiguous or incomplete requirements
- Technical decisions that affect architecture or user experience
- Trade-offs that require business context

Do not make assumptions on important decisions — get clarification first.

---

## Workflow Steps

### [x] Step: Technical Specification
<!-- chat-id: 1e2bf784-9b8a-4d47-95c1-e7f4d0a3902b -->

**Complexity**: Medium

Technical specification created in `spec.md`. The task involves creating a Chrome extension with Manifest V3 that communicates via HTTP with a Python Flask echo server on localhost.

---

### [x] Step: Create Python Echo Server
<!-- chat-id: 8793c5b4-e0f8-4a68-989b-32729409163c -->

Create the backend server with Flask that will receive and echo messages from the extension.

**Tasks**:
1. Create `/server` directory
2. Create `requirements.txt` with Flask and flask-cors dependencies
3. Implement `server.py` with:
   - Flask app initialization
   - CORS configuration for localhost
   - POST `/echo` endpoint that returns received data
   - JSON request/response handling
   - Server logging

**Verification**:
- Run `pip install -r requirements.txt`
- Start server with `python server.py`
- Verify server runs on `http://localhost:5000`
- Test endpoint with curl or Postman

---

### [x] Step: Create Chrome Extension Structure
<!-- chat-id: c3e84807-78f5-47ef-879f-9b0fd708234e -->

Set up the Chrome extension with Manifest V3 and basic UI.

**Tasks**:
1. Create `/extension` directory
2. Create `manifest.json` with:
   - Manifest V3 format
   - Extension metadata (name, version, description)
   - Popup configuration
   - Host permissions for `http://localhost:*/*`
3. Create `popup.html` with:
   - Input field for message
   - Send button
   - Response display area
   - Basic styling

**Verification**:
- Load extension in Chrome (`chrome://extensions/` in developer mode)
- Verify extension icon appears
- Verify popup opens when clicked

---

### [x] Step: Implement Extension Communication Logic
<!-- chat-id: 28771ba1-9d03-46ba-b599-d6c00cbebb71 -->

Implement the JavaScript logic for HTTP communication between extension and server.

**Tasks**:
1. Create `popup.js` with:
   - Event listener for send button
   - Fetch API request to `http://localhost:5000/echo`
   - JSON payload with message and timestamp
   - Response handling and UI update
   - Error handling for server connection failures
2. Link script in `popup.html`

**Verification**:
- With server running, send test message from extension
- Verify response displays correctly in popup
- Test error handling by stopping server
- Verify multiple consecutive requests work

---

### [x] Step: Final Testing and Documentation
<!-- chat-id: cd6f9ea1-31cf-4f95-9e9e-c866f04f7eef -->

Perform end-to-end testing and create completion report.

**Tasks**:
1. Test complete workflow:
   - Start server
   - Load extension
   - Send various messages
   - Verify responses
2. Test error scenarios:
   - Server not running
   - Network errors
   - Invalid JSON responses
3. Verify CORS configuration
4. Create `report.md` with:
   - Implementation summary
   - Testing results
   - Known issues or limitations
   - Usage instructions

**Verification**:
- All test cases pass
- Extension and server work reliably
- Documentation complete
