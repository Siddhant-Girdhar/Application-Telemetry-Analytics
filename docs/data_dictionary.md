We'll use five related datasets.
Dataset 1 — AppRequests
Primary request dataset
One row represents one incoming application request.
Column	Data type	Purpose
RequestId	String	Unique request identifier
Timestamp	Datetime	When request occurred
UserId	String	User making the request
ServiceName	String	Application service
ApiName	String	API endpoint
HttpMethod	String	GET, POST, PUT, DELETE
StatusCode	Integer	HTTP response code
DurationMs	Integer	Request duration
Success	Boolean	Whether request succeeded
CorrelationId	String	Connects related telemetry
Region	String	Request region

Dataset 2 — AppExceptions
One row represents one application exception.
Column	Data type	Purpose
ExceptionId	String	Unique exception identifier
Timestamp	Datetime	Exception time
RequestId	String	Related request
CorrelationId	String	Related operation
ServiceName	String	Service generating exception
ExceptionType	String	Type of error
Message	String	Error description
Severity	String	Warning, Error, Critical

Dataset 3 — AppDependencies
One row represents one external or internal dependency call.
Column	Data type	Purpose
DependencyId	String	Unique dependency record
Timestamp	Datetime	Dependency call time
RequestId	String	Parent request
CorrelationId	String	Related operation
ServiceName	String	Calling service
DependencyName	String	Database or external API
DependencyType	String	SQL, HTTP, Cache
DurationMs	Integer	Dependency duration
Success	Boolean	Whether call succeeded
ResultCode	String	Result or response code

Dataset 4 — AppTraces
One row represents an application trace/log event.
Column	Data type	Purpose
TraceId	String	Unique trace identifier
Timestamp	Datetime	Event time
RequestId	String	Related request
CorrelationId	String	Related operation
ServiceName	String	Source service
Severity	String	Information, Warning, Error
Message	String	Log message
OperationName	String	Operation being performed

Dataset 5 — AppUsers
One row represents one application user.
Column	Data type	Purpose
UserId	String	Unique user identifier
Region	String	User region
UserSegment	String	Customer segment
SignupDate	Datetime	Account creation date
Platform	String	Web, Android, iOS


## Primary keys and foreign keys
Dataset	Primary key	Foreign key
AppRequests	RequestId	UserId
AppExceptions	ExceptionId	RequestId
AppDependencies	DependencyId	RequestId
AppTraces	TraceId	RequestId
AppUsers	UserId	None




## How the datasets connect
AppUsers

UserId — unique user

UserId  --> AppRequests

AppRequests

RequestId — unique request · CorrelationId — operation link

RequestId --> Exceptions


RequestId  --> Dependencies


RequestId  --> Traces

