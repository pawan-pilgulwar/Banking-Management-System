from app import create_app
from app.config import Config
import os

app = create_app()

if __name__ == '__main__':
    # Get port from environment (Render sets PORT variable)
    port = int(os.environ.get('PORT', 5000))
    
    # Debug mode based on environment
    debug = not Config.IS_PRODUCTION
    
    app.run(debug=debug, host='0.0.0.0', port=port)
