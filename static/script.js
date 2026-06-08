function togglePriceFields() {
    const orderType = document.getElementById('order_type').value;
    const priceGroup = document.getElementById('price_group');
    const stopPriceGroup = document.getElementById('stop_price_group');
    
    // Hide both first
    priceGroup.classList.add('hidden');
    stopPriceGroup.classList.add('hidden');
    
    // Remove required attributes
    document.getElementById('price').removeAttribute('required');
    document.getElementById('stop_price').removeAttribute('required');

    if (orderType === 'LIMIT') {
        priceGroup.classList.remove('hidden');
        document.getElementById('price').setAttribute('required', 'true');
    } else if (orderType === 'STOP_MARKET') {
        stopPriceGroup.classList.remove('hidden');
        document.getElementById('stop_price').setAttribute('required', 'true');
    }
}

function addLog(message, type = 'info') {
    const consoleOutput = document.getElementById('consoleOutput');
    const time = new Date().toLocaleTimeString();
    
    const logEntry = document.createElement('div');
    logEntry.className = `log-entry ${type}`;
    logEntry.innerHTML = `[${time}] ${message}`;
    
    consoleOutput.appendChild(logEntry);
    consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

document.getElementById('orderForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const btn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const btnSpinner = document.getElementById('btnSpinner');
    
    // UI Loading state
    btn.disabled = true;
    btnText.classList.add('hidden');
    btnSpinner.classList.remove('hidden');
    
    const formData = {
        symbol: document.getElementById('symbol').value.toUpperCase(),
        side: document.getElementById('side').value,
        order_type: document.getElementById('order_type').value,
        quantity: parseFloat(document.getElementById('quantity').value)
    };

    if (formData.order_type === 'LIMIT') {
        formData.price = parseFloat(document.getElementById('price').value);
    } else if (formData.order_type === 'STOP_MARKET') {
        formData.stop_price = parseFloat(document.getElementById('stop_price').value);
    }

    addLog(`Sending ${formData.order_type} order for ${formData.quantity} ${formData.symbol}...`, 'info');

    try {
        const response = await fetch('/api/order', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        const result = await response.json();

        if (response.ok) {
            addLog(`✅ Order Success! ID: ${result.data.order_id} | Status: ${result.data.status}`, 'success');
            addLog(`Executed: ${result.data.executed_qty} @ $${result.data.avg_price || formData.price || 'Market'}`, 'success');
        } else {
            addLog(`❌ Error: ${JSON.stringify(result.detail)}`, 'error');
        }
    } catch (err) {
        addLog(`❌ Network Error: ${err.message}`, 'error');
    } finally {
        // Reset UI
        btn.disabled = false;
        btnText.classList.remove('hidden');
        btnSpinner.classList.add('hidden');
    }
});
