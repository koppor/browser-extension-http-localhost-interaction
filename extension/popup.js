document.addEventListener('DOMContentLoaded', function() {
  const messageInput = document.getElementById('messageInput');
  const sendButton = document.getElementById('sendButton');
  const responseDiv = document.getElementById('response');
  const responseContent = document.getElementById('responseContent');

  sendButton.addEventListener('click', sendMessage);
  
  messageInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
      sendMessage();
    }
  });

  async function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message) {
      showResponse('Please enter a message', 'error');
      return;
    }

    sendButton.disabled = true;
    sendButton.textContent = 'Sending...';

    const payload = {
      message: message,
      timestamp: new Date().toISOString()
    };

    try {
      const response = await fetch('http://localhost:5000/echo', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        throw new Error(`Server responded with status: ${response.status}`);
      }

      const data = await response.json();
      
      const formattedResponse = `
        <strong>Echo from server:</strong><br>
        Message: ${data.echoed_data.message}<br>
        Client Timestamp: ${data.echoed_data.timestamp}<br>
        Server Timestamp: ${data.server_timestamp}
      `;
      
      showResponse(formattedResponse, 'success');
      
      messageInput.value = '';
      
    } catch (error) {
      let errorMessage = 'Failed to connect to server. ';
      
      if (error.message.includes('Failed to fetch')) {
        errorMessage += 'Make sure the Python server is running on http://localhost:5000';
      } else {
        errorMessage += error.message;
      }
      
      showResponse(errorMessage, 'error');
    } finally {
      sendButton.disabled = false;
      sendButton.textContent = 'Send to Server';
    }
  }

  function showResponse(content, type) {
    responseContent.innerHTML = content;
    responseContent.className = `response-content ${type}`;
    responseDiv.classList.add('show');
  }
});
