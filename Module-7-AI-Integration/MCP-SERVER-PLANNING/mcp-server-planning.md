
# MCP Server Planning for a RESTful Application

## 1. RESTful API Selection and Architecture

I will use the Open-Meteo Weather API from my Module 4 assignment to plan an MCP server that allows an AI assistant to retrieve and explain weather forecasts. Open-Meteo provides temperature, precipitation, and weather conditions in JSON format. The MCP server will act as a bridge between the AI assistant and the RESTful API, allowing users to request weather information using natural language. This API is suitable because its weather data can help the AI answer questions and summarize forecasts. The design follows REST principles by using resource URLs, GET requests, and stateless communication. Each request will include the necessary location and forecast parameters without depending on previous requests.
My planned Flask REST API will support four CRUD operations for saved weather requests:

* GET: Retrieve saved weather requests.
* POST: Create a weather request.
* PUT: Update an existing request.
* DELETE: Remove a saved request.

The planned REST API will use /api/weather-requests for GET and POST requests and /api/weather-requests/{id} for PUT and DELETE requests. Each saved request will have a unique ID and will be stored in SQLite. The weather forecast endpoint, /api/weather/forecast, will retrieve information from Open-Meteo without changing stored data.

## 2. MCP Capability Mapping and Protocol Adherence

The MCP server will provide three capabilities: Tools, Resources, and Prompts. Tools will allow the AI assistant to request weather forecasts using a `get_weather_forecast` function with a city name and number of forecast days. Resources will provide weather data through a URI such as `weather://forecast/{city}`, allowing the AI to access forecast information. Prompts will provide reusable instructions through a `summarize_weather` function that helps the AI explain weather conditions in simple language.

The server will use Python FastMCP decorators such as `@mcp.tool()`, `@mcp.resource()`, and `@mcp.prompt()` to define these capabilities. Tool inputs will use a schema requiring a valid city name and a forecast duration of either 3 or 7 days. MCP will use JSON-RPC 2.0 messages to communicate between the AI client and server, including requests, responses, and structured errors. The server will retrieve weather information from Open-Meteo using RESTful GET requests and return structured results to the AI assistant.

The MCP server will use Streamable HTTP transport with JSON-RPC 2.0. The get_weather_forecast tool will accept a city as a string and forecast days as an integer (3 or 7), returning structured JSON. Resources will use URIs such as weather://forecast/{city}/{days} to identify specific forecasts. The summarize_weather prompt will collect the required information before the tool is called.

## 3. Interaction Flow, Validation, and Error Management

When a user requests weather information, the AI client will send a JSON-RPC request to the MCP server. The server will validate the city name and forecast duration before making asynchronous GET requests to Open-Meteo. It will first retrieve the city's coordinates using the Geocoding API and then request the weather forecast. The server will process the JSON response and return the weather information to the AI assistant in a structured format.

The server will reject empty city names, invalid characters, and forecast durations other than 3 or 7 days. Read operations will only retrieve weather data, while write operations will be handled separately by the planned Flask backend. If an error occurs, such as an invalid location, API timeout, or unavailable service, the server will return a clear error message explaining the problem. The AI assistant can then inform the user and suggest correcting the location or trying again. No weather data will be modified during forecast retrieval.

The MCP server will use the @mcp.tool() decorator to define functions with descriptions and parameter schemas. HTTPX will make asynchronous GET requests to the REST API. If the API returns HTTP 500, the server will return an MCP tool error containing a readable message such as "Weather service temporarily unavailable. Please try again." JSON responses will be formatted into structured results for the AI assistant. Prompts will only collect information, while tools will handle GET, POST, PUT, and DELETE operations.

## 4. Technical Architecture and Implementation Planning

The MCP server will use Python 3, the MCP Python SDK with FastMCP, and HTTPX for asynchronous REST API requests. Open-Meteo will provide the weather data, while the planned Flask REST API will handle separate form submissions. Visual Studio Code will be used for development, GitHub for version control, and the MCP Inspector for testing tools, resources, and prompts. Pytest will be used to test input validation, API responses, and error handling.

SQLite will store saved weather requests, and Python type annotations will define tool input schemas. Testing will include CRUD operations, invalid inputs, API failures, and JSON-RPC communication. Deployment will use HTTPS, authentication for protected operations, and secure Streamable HTTP configuration.

### Implementation Steps

1. Set up a Python virtual environment, install the MCP SDK, HTTPX, and Pytest, and create the project files in VS Code.
2. Configure the MCP server and define weather tools, resources, and prompts using FastMCP decorators.
3. Implement asynchronous GET requests to the Open-Meteo Geocoding and Forecast APIs.
4. Add input schemas, validation rules, JSON response formatting, and error handling.
5. Test valid and invalid inputs, API timeouts, JSON-RPC communication, and MCP capabilities using Pytest and MCP Inspector.
6. Review the documentation, upload the project to GitHub, and prepare the server for deployment using Streamable HTTP transport with appropriate security settings.
