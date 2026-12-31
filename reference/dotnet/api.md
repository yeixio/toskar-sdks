# Every route on `toskar.Api`

*Generated from `Generated/ToskarApi.cs`, which `dotnet/scripts/generate.py` writes from Toskar Core's API spec.*

One async method for each operation, named after its operationId, and each takes a `CancellationToken`. An error answer throws a `ToskarException`. The models are in `Toskar.Models` (`M.` below), and every field is described at [toskar.ai/developers/api](https://toskar.ai/developers/api).

### AcceptInviteAsync(token, body)

Use a one-time link to set a username and password, or a new password, and sign in

Parameters:

- `token`: The token.
- `body`: The request.

```csharp
Task<M.Principal> AcceptInviteAsync(string token, M.AcceptInviteRequest body, CancellationToken cancellationToken = default)
```

### AcceptMemoryChangeAsync(id)

Accept a suggested change to a memory you saved

Learning never changes a memory the person saved on its own; it suggests the change (#1589, contract 1.152). Accepting makes it, and it can then be undone like a learned change.

Parameters:

- `id`: The id.

```csharp
Task<M.MemoryChange> AcceptMemoryChangeAsync(string id, CancellationToken cancellationToken = default)
```

### AddClonedVoiceAsync(body)

Make a voice from a recording (#1319)

audio is a 16-bit PCM WAV of one person speaking, 3 to 60 seconds, as base64; the first 20 seconds are kept, in mono at 24 kHz. The voice is then a choice for every language cloning speaks. Admins only (contract 1.160).

Parameters:

- `body`: The request.

```csharp
Task<M.VoiceSettings> AddClonedVoiceAsync(M.AddClonedVoiceRequest body, CancellationToken cancellationToken = default)
```

### AddCompanionDeviceAsync(body)

Connect a companion device, such as a watch with its phone

A connected device asks for a key of its own for a device that goes along with it (yeixio/toskar-apps#213), for the same person, so it shows in Devices and can be disconnected on its own. It works from anywhere, as no code is typed. The answer is the same as POST /devices/pair's. A person may have 20 connected devices.

Parameters:

- `body`: The request.

```csharp
Task<M.PairedDevice> AddCompanionDeviceAsync(M.AddCompanionDeviceRequest body, CancellationToken cancellationToken = default)
```

### AddConversationsAsync(id, body)

Add chats as training material

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task<M.TrainingMaterial> AddConversationsAsync(string id, M.AddConversationsRequest body, CancellationToken cancellationToken = default)
```

### AddExampleAsync(id, body)

Add an example

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task AddExampleAsync(string id, M.AddExampleRequest body, CancellationToken cancellationToken = default)
```

### AddMaterialAsync(id, body)

Add material

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task<M.TrainingMaterial> AddMaterialAsync(string id, M.AddMaterialRequest body, CancellationToken cancellationToken = default)
```

### AddMCPServerAsync(body)

Check a tool source connects and list its tools, then store it and add the tools

Send a gallery entry ({"preset", "values"}), a spec ({"spec", "values"}), or a server from another app ({"import": {"app", "name"}}), or a bundle file's id ({"bundle", "values"}, contract 1.210). redirect_base is the address the browser uses, for a sign-in. When the service needs a sign-in, the source is stored and sign_in_url is returned.

Parameters:

- `body`: The request.

```csharp
Task AddMCPServerAsync(M.AddMCPServerRequest? body = null, CancellationToken cancellationToken = default)
```

### AddMemoryAsync(body)

Add a memory; an existing equal memory is returned instead

Parameters:

- `body`: The request.

```csharp
Task<M.Memory> AddMemoryAsync(M.AddMemoryRequest body, CancellationToken cancellationToken = default)
```

### AddPersonAsync(body)

Add a person and make their invite link (Admins add Members and Visitors; the Owner adds Admins too)

Parameters:

- `body`: The request.

```csharp
Task<M.AddedPerson> AddPersonAsync(M.AddPersonRequest body, CancellationToken cancellationToken = default)
```

### AddProjectFileAsync(id, body)

Add a file to a project

The file joins the project's knowledge, which its chats search. A file with the same name is replaced. One that can't be read is refused.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Project> AddProjectFileAsync(string id, M.AddProjectFileRequest body, CancellationToken cancellationToken = default)
```

### AddReolinkCameraAsync(body)

Connect a Reolink camera with an address of its own beside the connection's (#1476)

Takes the same values as the connection. Its devices have its ID after the @, such as person@c1, or person@c1.4 for channel 4 when it's a hub. Admins only (contract 1.166).

Parameters:

- `body`: The request.

```csharp
Task<M.ConnectorStatus> AddReolinkCameraAsync(M.AddReolinkCameraRequest body, CancellationToken cancellationToken = default)
```

### AddSharedListItemAsync(id, body)

Add to a shared list

What is already on the list is returned instead, and what was checked off is put back.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.SharedListItem> AddSharedListItemAsync(string id, M.AddSharedListItemRequest body, CancellationToken cancellationToken = default)
```

### AddWebAPIAsync(body)

Add a web API as tools: an OpenAPI description, or a single request; Admin

Parameters:

- `body`: The request.

```csharp
Task<M.WebAPI> AddWebAPIAsync(M.WebAPIInput body, CancellationToken cancellationToken = default)
```

### AnswerMoveAsync(body)

Allow or refuse the paired computer that asked to take over (Admin)

Allowing gives that computer everything here, including every person's chats and the saved keys.

Parameters:

- `body`: The request.

```csharp
Task<M.MoveStatus> AnswerMoveAsync(M.MoveAnswer body, CancellationToken cancellationToken = default)
```

### AnthropicCountTokensAsync()

About how many tokens a Messages request's input takes

The same body as /v1/messages; answers {"input_tokens"} from an estimate (#843, contract 1.72).

```csharp
Task AnthropicCountTokensAsync(CancellationToken cancellationToken = default)
```

### AnthropicMessagesAsync(body)

Anthropic-compatible messages, for coding agents

Anthropic's Messages format, driving a chat model on this computer directly with the request's own tools, as raw:<model> does on /v1/chat/completions (#843, contract 1.72). model is a model id, with or without raw:. Text, image, tool_use, and tool_result blocks, tools with input_schema, tool_choice (auto, any, tool, none), stop_sequences, and sampling are converted to the model's Chat Completions and back. With stream, the answer comes as Anthropic's events (message_start, content_block_start, content_block_delta with text_delta or input_json_delta, content_block_stop, message_delta, message_stop). The key may also come as x-api-key, and needs raw access, as raw:<model> does. Errors use Anthropic's shape, {"type":"error","error":{"type","message"}}. model swarm:<profile> (#1135, contract 1.88) spreads a request with tools to the least busy of the profile's swarm models and computers, as raw, and runs a full swarm for one without, answering with the coordinator's answer after a thinking block of its progress.

Parameters:

- `body`: The request.

```csharp
Task AnthropicMessagesAsync(M.AnthropicMessagesRequest body, CancellationToken cancellationToken = default)
```

### ApprovePairingAsync(id, body)

Approve a pairing offer

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.PairingSession> ApprovePairingAsync(string id, M.ApprovePairingRequest? body = null, CancellationToken cancellationToken = default)
```

### BrowseModelsAsync(q, limit)

Search Hugging Face for GGUF models

Parameters:

- `q`: The q.
- `limit`: The limit.

```csharp
Task<List<M.BrowseModel>> BrowseModelsAsync(string? q = null, long? limit = null, CancellationToken cancellationToken = default)
```

### CallPageToolAsync(id, page, body)

Run a tool for a page

Only a tool of the page's own source, which the source lets its pages use (#587, contract 1.216). It has the permission it has in the chat, so this may wait for tool.requested to be answered; its events carry page, page_source and tool_name. Answers as the source did, an MCP tool result.

Parameters:

- `id`: The id.
- `page`: The page.
- `body`: The request.

```csharp
Task<M.MCPToolResult> CallPageToolAsync(string id, string page, M.CallPageToolRequest body, CancellationToken cancellationToken = default)
```

### CancelBenchmarkAsync(id)

Cancel a running benchmark

Parameters:

- `id`: The id.

```csharp
Task<M.OK> CancelBenchmarkAsync(string id, CancellationToken cancellationToken = default)
```

### CancelDevicePairingAsync()

Stop showing the code

```csharp
Task CancelDevicePairingAsync(CancellationToken cancellationToken = default)
```

### CancelImageSetupAsync()

Stop the setup in progress; what was downloaded is kept and resumed next time

```csharp
Task<M.ImageSetup> CancelImageSetupAsync(CancellationToken cancellationToken = default)
```

### CancelRestoreAsync()

Cancel the backup waiting to be restored (Admin)

```csharp
Task<M.RestoreStatus> CancelRestoreAsync(CancellationToken cancellationToken = default)
```

### CancelSubscriptionCheckoutAsync()

Close the checkout opened here before it's paid (#1257)

Forgets the open Stripe checkout, so Toskar stops asking the relay about it and Settings offers the plans again. Admins only. 404 CHECKOUT_NONE when no checkout is open.

```csharp
Task CancelSubscriptionCheckoutAsync(CancellationToken cancellationToken = default)
```

### CancelTrainingJobAsync(id)

Cancel a training job

Parameters:

- `id`: The id.

```csharp
Task<M.TrainingJob> CancelTrainingJobAsync(string id, CancellationToken cancellationToken = default)
```

### CancelVideoSetupAsync()

Stop the setup in progress; what was downloaded is kept and resumed next time

```csharp
Task<M.ImageSetup> CancelVideoSetupAsync(CancellationToken cancellationToken = default)
```

### ChangeMyPasswordAsync(body)

Change your own password (#592)

With your current one. A password an Admin set with must_change is changed here before anything else works; until then other routes answer PASSWORD_CHANGE_REQUIRED. You're signed out everywhere else.

Parameters:

- `body`: The request.

```csharp
Task<M.Principal> ChangeMyPasswordAsync(M.ChangeMyPasswordRequest body, CancellationToken cancellationToken = default)
```

### ChangePersonAsync(id, body)

Rename, change the role of, disable, or enable a person

The Owner's role is fixed and they can't be disabled; nobody changes their own role or disables themselves. Disabling signs the person out everywhere and stops their keys.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Person> ChangePersonAsync(string id, M.ChangePersonRequest body, CancellationToken cancellationToken = default)
```

### ChatAsync(body, xToskarProject)

Send a chat message

Without stream, returns {content, metrics}. With stream, a server-sent event stream of token events, then done; an error event ends it early.

Parameters:

- `body`: The request.
- `xToskarProject`: The folder a client on this computer is working in, path-escaped: where a turn's commands run and what its file tools reach. Ignored from another computer.

```csharp
Task<M.ChatAnswer> ChatAsync(M.ChatRequest body, string? xToskarProject = null, CancellationToken cancellationToken = default)
```

### CheckConnectorAsync(id)

Check the stored credential again

Parameters:

- `id`: The id.

```csharp
Task CheckConnectorAsync(string id, CancellationToken cancellationToken = default)
```

### CheckMCPServerAsync(id)

Connect again and list the tools

Parameters:

- `id`: The id.

```csharp
Task CheckMCPServerAsync(string id, CancellationToken cancellationToken = default)
```

### CheckRemoteAccessAsync()

Check access from anywhere from outside, now (#546)

The relay reaches this computer from the internet, through its tunnel and each direct way in, as a paired device away from home does: TLS to this computer's certificate and GET /api/v1/health. It also runs on its own every 30 minutes and after the relay connects or the ways in change. Answers what GET /api/v1/remote-access does, with check updated. Admins only. 409 REMOTE_ACCESS_OFF when access from anywhere is off or its listener isn't up.

```csharp
Task CheckRemoteAccessAsync(CancellationToken cancellationToken = default)
```

### ClaimPairingAsync(body)

Pair using the code shown on the other computer

Parameters:

- `body`: The request.

```csharp
Task<M.PairingSession> ClaimPairingAsync(M.ClaimPairingRequest body, CancellationToken cancellationToken = default)
```

### ClassifyMaterialAsync(body)

Recommend whether material is for training, knowledge, or both

Parameters:

- `body`: The request.

```csharp
Task<M.ClassifiedMaterial> ClassifyMaterialAsync(M.ClassifyMaterialRequest body, CancellationToken cancellationToken = default)
```

### ClearAutomationRunsAsync(id, files)

Clear an automation's history

Removes the automation's finished runs (#1335, contract 1.118). Runs that may still be working stay. With files=true, the camera pictures its runs took go too. Chats a run was continued in stay. The automation's owner, or an Admin, may clear it.

Parameters:

- `id`: The id.
- `files`: Also delete the camera pictures the automation's runs took

```csharp
Task<M.ClearedRuns> ClearAutomationRunsAsync(string id, bool? files = null, CancellationToken cancellationToken = default)
```

### ClearCacheAsync(name)

Clear one cache

Parameters:

- `name`: The name.

```csharp
Task ClearCacheAsync(string name, CancellationToken cancellationToken = default)
```

### CloseChatBrowserAsync(id)

Stop the turn and close the chat's browser

Forgets the page and its sign-ins (contract 1.177).

Parameters:

- `id`: The id.

```csharp
Task CloseChatBrowserAsync(string id, CancellationToken cancellationToken = default)
```

### CompactConversationAsync(id)

Compact a chat now (#342)

Summarizes its older messages whatever its size, keeping the newest verbatim. NOTHING_TO_COMPACT for a chat too short.

Parameters:

- `id`: The id.

```csharp
Task<M.ConversationSummary> CompactConversationAsync(string id, CancellationToken cancellationToken = default)
```

### ConnectServiceAsync(id, body)

Check values with the service, then store them and add its tools

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task ConnectServiceAsync(string id, M.ConnectServiceRequest? body = null, CancellationToken cancellationToken = default)
```

### ContinueAutomationRunAsync(id, runId)

Open a run's result in a chat to reply to

Returns the chat the result was already posted to, or makes one with the result as its first answer, marked with meta.automation_run.

Parameters:

- `id`: The id.
- `runId`: The runId.

```csharp
Task<M.ContinuedRun> ContinueAutomationRunAsync(string id, string runId, CancellationToken cancellationToken = default)
```

### ConversationFromSummaryAsync(id)

A new chat that begins with this chat's summary (#342)

Parameters:

- `id`: The id.

```csharp
Task<M.Conversation> ConversationFromSummaryAsync(string id, CancellationToken cancellationToken = default)
```

### CreateAIAsync(body)

Create a specialized AI

Parameters:

- `body`: The request.

```csharp
Task<M.SpecializedAI> CreateAIAsync(M.CreateAIRequest body, CancellationToken cancellationToken = default)
```

### CreateAPIKeyAsync(body)

Create an API key; the secret is shown only in this response

Parameters:

- `body`: The request.

```csharp
Task<M.NewAPIKey> CreateAPIKeyAsync(M.CreateAPIKeyRequest body, CancellationToken cancellationToken = default)
```

### CreateAutomationAsync(body)

Create an automation

Parameters:

- `body`: The request.

```csharp
Task<M.Automation> CreateAutomationAsync(M.AutomationInput body, CancellationToken cancellationToken = default)
```

### CreateConversationAsync(body)

Create conversation

Parameters:

- `body`: The request.

```csharp
Task<M.Conversation> CreateConversationAsync(M.CreateConversationRequest? body = null, CancellationToken cancellationToken = default)
```

### CreateDiagnosticsAsync(body)

Create a diagnostics bundle

Parameters:

- `body`: The request.

```csharp
Task<M.DiagnosticsBundle> CreateDiagnosticsAsync(M.CreateDiagnosticsRequest? body = null, CancellationToken cancellationToken = default)
```

### CreateDraftedAutomationAsync(id, draftId)

Create the automation an answer drafted, as it was drafted

For the card under an answer with meta.automation (contract 1.185). The request can't change the draft, so a phone's key may make it. Creating it again returns the automation it already made.

Parameters:

- `id`: The id.
- `draftId`: The draft's id, from the answer's meta.automation

```csharp
Task<M.Automation> CreateDraftedAutomationAsync(string id, string draftId, CancellationToken cancellationToken = default)
```

### CreateExampleAIAsync()

Create the example specialized AI

```csharp
Task<M.SpecializedAI> CreateExampleAIAsync(CancellationToken cancellationToken = default)
```

### CreateJoinTokenAsync(body)

Make a one-time join token and the command that adds a computer to this network

The token is shown once and only its proof key is kept. It lasts `ttl_minutes` (15 by default, at most 1440) and can be used once. Refused with 409 when other computers can't reach this one's Bifrost.

Parameters:

- `body`: The request.

```csharp
Task<M.JoinTokenCreated> CreateJoinTokenAsync(M.CreateJoinTokenRequest? body = null, CancellationToken cancellationToken = default)
```

### CreateKnowledgeSourceAsync(body)

Connect a file, folder, upload, pasted text, database, or web API

Parameters:

- `body`: The request.

```csharp
Task<M.KnowledgeSource> CreateKnowledgeSourceAsync(M.CreateKnowledgeSourceRequest body, CancellationToken cancellationToken = default)
```

### CreateNotificationDestinationAsync(body)

Add an email or webhook destination; a webhook's signing secret is returned this once

Parameters:

- `body`: The request.

```csharp
Task<M.CreatedDestination> CreateNotificationDestinationAsync(M.NotificationDestinationInput body, CancellationToken cancellationToken = default)
```

### CreatePortalAsync(body)

Add a chat portal (#205)

slug (2 to 40 lowercase letters, digits, or dashes) and name are required. It starts with no tools, no memory, passcode access (passcode required), and on.

Parameters:

- `body`: The request.

```csharp
Task<M.Portal> CreatePortalAsync(JsonObject body, CancellationToken cancellationToken = default)
```

### CreatePrivateItemAsync(body)

Keep a private note, checklist, or table (#453)

Parameters:

- `body`: The request.

```csharp
Task<M.PrivateItem> CreatePrivateItemAsync(M.PrivateItemInput body, CancellationToken cancellationToken = default)
```

### CreateProfileAsync(body)

Create a profile

Parameters:

- `body`: The request.

```csharp
Task<JsonObject> CreateProfileAsync(JsonObject body, CancellationToken cancellationToken = default)
```

### CreateProjectAsync(body)

Make a project

Parameters:

- `body`: The request.

```csharp
Task<M.Project> CreateProjectAsync(M.ProjectInput body, CancellationToken cancellationToken = default)
```

### CreateSharedListAsync(body)

Make a shared list

Parameters:

- `body`: The request.

```csharp
Task<M.SharedList> CreateSharedListAsync(M.CreateSharedListRequest body, CancellationToken cancellationToken = default)
```

### CreateTaskAsync(body)

Run a prompt as a task

Parameters:

- `body`: The request.

```csharp
Task<M.ToskarTask> CreateTaskAsync(M.CreateTaskRequest body, CancellationToken cancellationToken = default)
```

### CreateVoicePersonaAsync(body)

Make a voice persona (#1319)

voice is one of language's voices from GET /api/v1/speech/voices; speed is 0.5 to 2, and 0 or omitted is 1. Admins only (contract 1.129).

Parameters:

- `body`: The request.

```csharp
Task<M.VoicePersonas> CreateVoicePersonaAsync(M.VoicePersona body, CancellationToken cancellationToken = default)
```

### DecideToolAsync(body)

Answer a tool approval request

Parameters:

- `body`: The request.

```csharp
Task<M.Status> DecideToolAsync(M.DecideToolRequest body, CancellationToken cancellationToken = default)
```

### DeleteAIAsync(id)

Delete a specialized AI

Parameters:

- `id`: Specialized AI id

```csharp
Task DeleteAIAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteAPIKeyAsync(id)

Delete an API key

Parameters:

- `id`: The id.

```csharp
Task DeleteAPIKeyAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteArtifactAsync(id)

Delete a file

Parameters:

- `id`: The id.

```csharp
Task DeleteArtifactAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteAutomationAsync(id)

Delete an automation

Parameters:

- `id`: The id.

```csharp
Task DeleteAutomationAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteAutomationRunAsync(id, runId)

Delete one finished run

A run that may still be working answers 409 AUTOMATION_RUN_IN_PROGRESS (#1335, contract 1.118).

Parameters:

- `id`: The id.
- `runId`: The runId.

```csharp
Task DeleteAutomationRunAsync(string id, string runId, CancellationToken cancellationToken = default)
```

### DeleteComfyWorkflowAsync(name)

Remove a saved ComfyUI workflow (Admin)

Parameters:

- `name`: The name.

```csharp
Task DeleteComfyWorkflowAsync(string name, CancellationToken cancellationToken = default)
```

### DeleteConversationAsync(id)

Delete conversation

Parameters:

- `id`: The id.

```csharp
Task DeleteConversationAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteConversationsAsync(body)

Delete several conversations

Deletes the caller's chats among ids, with their messages and files, in one request (#452, contract 1.25). Another person's chat, or one that doesn't exist, is skipped as not_found.

Parameters:

- `body`: The request.

```csharp
Task<M.ConversationsDeleted> DeleteConversationsAsync(M.DeleteConversationsRequest body, CancellationToken cancellationToken = default)
```

### DeleteDataMeaningAsync(id, mid)

Forget a saved meaning

Parameters:

- `id`: The id.
- `mid`: The mid.

```csharp
Task DeleteDataMeaningAsync(string id, string mid, CancellationToken cancellationToken = default)
```

### DeleteExampleAsync(id, eid)

Delete an example

Parameters:

- `id`: Specialized AI id
- `eid`: The eid.

```csharp
Task DeleteExampleAsync(string id, string eid, CancellationToken cancellationToken = default)
```

### DeleteExportAsync(id, rev)

Delete an exported file

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task DeleteExportAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### DeleteKnowledgeSourceAsync(id)

Remove a source and its index

Parameters:

- `id`: The id.

```csharp
Task DeleteKnowledgeSourceAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteMaterialAsync(id, mid)

Remove material

Parameters:

- `id`: Specialized AI id
- `mid`: The mid.

```csharp
Task DeleteMaterialAsync(string id, string mid, CancellationToken cancellationToken = default)
```

### DeleteMemoryAsync(id)

Delete a memory

Parameters:

- `id`: The id.

```csharp
Task DeleteMemoryAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteModelAsync(id, body, nodeId)

Delete a model file

Parameters:

- `id`: The id.
- `body`: The request.
- `nodeId`: The nodeId.

```csharp
Task DeleteModelAsync(string id, M.DeleteModelRequest? body = null, string? nodeId = null, CancellationToken cancellationToken = default)
```

### DeleteModelRatingAsync(id)

Remove this person's rating, withdrawing it first if it was shared

Parameters:

- `id`: The id.

```csharp
Task DeleteModelRatingAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteMovedModelsAsync()

Delete the models left on the computer Toskar moved from (Admin)

Deletes the model files the new computer copied, when they are still here as they were and no model installed here now uses them. Nothing else in the models folder is touched (contract 1.176,

```csharp
Task<M.MoveStatus> DeleteMovedModelsAsync(CancellationToken cancellationToken = default)
```

### DeleteNotificationDestinationAsync(id)

Remove a destination, its stored secret, and its waiting deliveries

Parameters:

- `id`: The id.

```csharp
Task DeleteNotificationDestinationAsync(string id, CancellationToken cancellationToken = default)
```

### DeletePortalAsync(id)

Remove a chat portal (#205)

Its guests can no longer chat.

Parameters:

- `id`: The id.

```csharp
Task DeletePortalAsync(string id, CancellationToken cancellationToken = default)
```

### DeletePrivateItemAsync(id)

Delete a private item (#453)

Parameters:

- `id`: The id.

```csharp
Task DeletePrivateItemAsync(string id, CancellationToken cancellationToken = default)
```

### DeletePrivateItemsAsync(body)

Delete several private items (#453)

Parameters:

- `body`: The request.

```csharp
Task<M.PrivateDeleted> DeletePrivateItemsAsync(M.DeletePrivateItemsRequest body, CancellationToken cancellationToken = default)
```

### DeleteProfileAsync(id)

Delete a custom profile

Parameters:

- `id`: The id.

```csharp
Task DeleteProfileAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteProjectAsync(id, chats)

Delete a project

Deletes the project with its files and its memories. Its chats move out of it, keeping their own folder, unless chats is delete.

Parameters:

- `id`: The id.
- `chats`: delete deletes the project's chats too, with their files.

```csharp
Task DeleteProjectAsync(string id, string? chats = null, CancellationToken cancellationToken = default)
```

### DeleteRunRecordsAsync()

Delete run records now

```csharp
Task DeleteRunRecordsAsync(CancellationToken cancellationToken = default)
```

### DeleteSharedListAsync(id)

Delete a shared list and what is on it

For the person who made it, and Admins.

Parameters:

- `id`: The id.

```csharp
Task DeleteSharedListAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteSwarmAsync(id)

Delete a swarm

Deletes the record, and the branches a task swarm kept in its folder. Its chats stay, as ordinary chats in its project. A running swarm is refused with SWARM_RUNNING; stop it first.

Parameters:

- `id`: The id.

```csharp
Task DeleteSwarmAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteVoicePersonaAsync(id)

Delete a voice persona (#1319)

Whoever picked it goes back to each language's own voice. Admins only (contract 1.129).

Parameters:

- `id`: The id.

```csharp
Task<M.VoicePersonas> DeleteVoicePersonaAsync(string id, CancellationToken cancellationToken = default)
```

### DeleteWebAPIAsync(id)

Remove a web API, its key, and its tools

Parameters:

- `id`: The id.

```csharp
Task DeleteWebAPIAsync(string id, CancellationToken cancellationToken = default)
```

### DeployedAIsAsync()

Deployed specialized AIs, as model ids sai:<slug>

```csharp
Task<List<M.Model>> DeployedAIsAsync(CancellationToken cancellationToken = default)
```

### DeployRevisionAsync(id, rev)

Deploy an evaluated revision

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task<M.SpecializedAI> DeployRevisionAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### DescribeToolAsync(id)

One tool's descriptor

Parameters:

- `id`: The id.

```csharp
Task<M.ToolDescriptor> DescribeToolAsync(string id, CancellationToken cancellationToken = default)
```

### DetectComfyWorkflowAsync(body)

Find a workflow's prompt, negative prompt, seed, picture, and size inputs (Admin)

Parameters:

- `body`: The request.

```csharp
Task<M.ComfyWorkflowInputs> DetectComfyWorkflowAsync(M.DetectComfyWorkflowRequest body, CancellationToken cancellationToken = default)
```

### DisconnectMyDeviceAsync(id)

Disconnect one of your devices (#206)

Parameters:

- `id`: The id.

```csharp
Task DisconnectMyDeviceAsync(string id, CancellationToken cancellationToken = default)
```

### DisconnectServiceAsync(id)

Delete the stored credential and remove the service's tools

Parameters:

- `id`: The id.

```csharp
Task DisconnectServiceAsync(string id, CancellationToken cancellationToken = default)
```

### DisconnectThisDeviceAsync()

Disconnect this device, with its companions (#766)

A device's own key disconnects it, as the apps do when the person removes this computer. Its key and its companions' keys, such as its watch's, are revoked, and their notifications stop.

```csharp
Task DisconnectThisDeviceAsync(CancellationToken cancellationToken = default)
```

### DismissLastStopAsync()

Dismiss the last unexpected stop

Forgets it, once it was reported or put away. Admins only (contract 1.171).

```csharp
Task DismissLastStopAsync(CancellationToken cancellationToken = default)
```

### DismissMemoryChangeAsync(id)

Turn a suggested change down

Parameters:

- `id`: The id.

```csharp
Task DismissMemoryChangeAsync(string id, CancellationToken cancellationToken = default)
```

### DismissModelRatingAsync(id)

Stop asking for a rating of a model

Parameters:

- `id`: The id.

```csharp
Task DismissModelRatingAsync(string id, CancellationToken cancellationToken = default)
```

### DismissNotificationAsync(id)

Hide a notification from the notification center

Parameters:

- `id`: The id.

```csharp
Task DismissNotificationAsync(string id, CancellationToken cancellationToken = default)
```

### DownloadExportAsync(id, rev)

Download the exported GGUF

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task<byte[]> DownloadExportAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### EditConversationSummaryAsync(id, body)

Correct a chat's summary (#342)

Later summaries keep the correction.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ConversationSummary> EditConversationSummaryAsync(string id, M.EditConversationSummaryRequest body, CancellationToken cancellationToken = default)
```

### EnterPortalAsync(slug)

Enter a portal as its guest (#205)

With passcode when the portal has one. Makes this browser the portal's guest, signed in by a toskar_portal_<slug> cookie that counts only on requests carrying X-Toskar-Portal. A guest reaches only the portal's chat, with the portal's profile, tools, memory, and language.

Parameters:

- `slug`: The slug.

```csharp
Task<M.EnteredPortal> EnterPortalAsync(string slug, CancellationToken cancellationToken = default)
```

### EvaluateRevisionAsync(id, rev)

Compare a revision with the base model

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task<M.Evaluation> EvaluateRevisionAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### ExportDiagnosticsAsync(includeConversations)

Create a diagnostics bundle (a zip without secrets or private keys)

Parameters:

- `includeConversations`: The includeConversations.

```csharp
Task<M.DiagnosticsBundle> ExportDiagnosticsAsync(string? includeConversations = null, CancellationToken cancellationToken = default)
```

### ExportRevisionAsync(id, rev)

Export a revision as one GGUF file

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task<M.ExportStatus> ExportRevisionAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### ExportStatusAsync(id, rev)

Export status of a revision

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```csharp
Task<M.ExportStatus> ExportStatusAsync(string id, string rev, CancellationToken cancellationToken = default)
```

### FindModelsInOtherAppsAsync()

Models other local AI apps keep on this computer

GGUF models LM Studio, Ollama (through its manifests), llama.cpp, and GPT4All already downloaded, to add with POST /api/v1/models/import without downloading them again. Only headers and Ollama's manifests are read; incomplete files and vision projectors are left out (#467). GGUF files put in Toskar's own models folder by hand that aren't models yet come first, as app toskar; one is always added in place (#763). Models in Apple's MLX format are listed too, from the same folders and Hugging Face's cache, with why one can't run here as unsupported (#72, contract 1.169).

```csharp
Task<M.FoundModels> FindModelsInOtherAppsAsync(CancellationToken cancellationToken = default)
```

### FinishMCPSignInAsync(body)

Finish a sign-in with the address the browser ended on, from a browser on another computer (contract 1.168)

Parameters:

- `body`: The request.

```csharp
Task FinishMCPSignInAsync(M.FinishMCPSignInRequest? body = null, CancellationToken cancellationToken = default)
```

### ForgetLearnedServiceAsync(service)

Forget what was learned about one service

Parameters:

- `service`: The service.

```csharp
Task ForgetLearnedServiceAsync(string service, CancellationToken cancellationToken = default)
```

### ForgetLearnedServicesAsync()

Forget what was learned about every service

```csharp
Task ForgetLearnedServicesAsync(CancellationToken cancellationToken = default)
```

### ForgetOwnAvatarAsync()

Go back to the default character

```csharp
Task ForgetOwnAvatarAsync(CancellationToken cancellationToken = default)
```

### ForgetOwnThinkingSoundAsync()

Go back to the bubbles

```csharp
Task ForgetOwnThinkingSoundAsync(CancellationToken cancellationToken = default)
```

### GetAboutAsync()

AGPL corresponding-source offer

```csharp
Task<M.SourceOffer> GetAboutAsync(CancellationToken cancellationToken = default)
```

### GetAccessRecordAsync(action, personId, before, limit, format)

Who signed in, opened, changed, or deleted what, newest first (#232, contract 1.190)

For Admins. on and keep_days are the record's settings, entries is a page of it, and next is the before that lists the entries after these. An entry has names and IDs, never what a chat or file says. Reading the record is an entry too.

Parameters:

- `action`: The action.
- `personId`: The personId.
- `before`: The before.
- `limit`: Up to 500; 50 when it's left out
- `format`: csv answers with the whole record as a file

```csharp
Task<M.AccessRecordPage> GetAccessRecordAsync(string? action = null, string? personId = null, long? before = null, long? limit = null, string? format = null, CancellationToken cancellationToken = default)
```

### GetAIAsync(id)

A specialized AI with its materials, revisions, and jobs

Parameters:

- `id`: Specialized AI id

```csharp
Task<M.SpecializedAI> GetAIAsync(string id, CancellationToken cancellationToken = default)
```

### GetApiTLSAsync()

How the API speaks HTTPS on the local network (#213)

```csharp
Task<M.TLSInfo> GetApiTLSAsync(CancellationToken cancellationToken = default)
```

### GetArtifactAsync(id)

One file

Parameters:

- `id`: The id.

```csharp
Task<M.Artifact> GetArtifactAsync(string id, CancellationToken cancellationToken = default)
```

### GetArtifactContentAsync(id, inline)

A file's content

Parameters:

- `id`: The id.
- `inline`: 1 shows a PDF or image in the browser instead of downloading it

```csharp
Task<byte[]> GetArtifactContentAsync(string id, string? inline = null, CancellationToken cancellationToken = default)
```

### GetAutomationAsync(id)

An automation with its run history

Parameters:

- `id`: The id.

```csharp
Task<M.AutomationDetail> GetAutomationAsync(string id, CancellationToken cancellationToken = default)
```

### GetBackupAsync()

Backup settings, the last result, and the backups in the folder (Admin)

```csharp
Task<M.BackupStatus> GetBackupAsync(CancellationToken cancellationToken = default)
```

### GetBenchmarkAsync(id)

Get benchmark job status and results

Parameters:

- `id`: The id.

```csharp
Task<M.BenchmarkJob> GetBenchmarkAsync(string id, CancellationToken cancellationToken = default)
```

### GetCameraPictureAsync(device)

What a Reolink camera sees now (#1476)

Admins only (contract 1.166). The picture isn't kept.

Parameters:

- `device`: The device.

```csharp
Task<byte[]> GetCameraPictureAsync(string? device = null, CancellationToken cancellationToken = default)
```

### GetCapabilitiesAsync(ask)

Capability inventory: what Toskar can do right now

Parameters:

- `ask`: A question such as "Can you generate an image?"; returns the abilities that answer it

```csharp
Task<JsonNode?> GetCapabilitiesAsync(string? ask = null, CancellationToken cancellationToken = default)
```

### GetChatBrowserAsync(id, after)

What the chat's browser shows, live

For watching Toskar in its browser (contract 1.177, #1370). With after, the version last seen, it waits up to 20 seconds for something newer, so ask again and again to follow it. A picture comes only when it's newer than after.

Parameters:

- `id`: The id.
- `after`: The after.

```csharp
Task<M.BrowserView> GetChatBrowserAsync(string id, long? after = null, CancellationToken cancellationToken = default)
```

### GetChatImportsAsync()

How many of your chats were imported (#1359)

```csharp
Task<M.ChatImports> GetChatImportsAsync(CancellationToken cancellationToken = default)
```

### GetChatShareAsync(id)

A chat's read-only page on the network, empty when it isn't shared (contract 1.153)

Parameters:

- `id`: The id.

```csharp
Task<M.ChatShare> GetChatShareAsync(string id, CancellationToken cancellationToken = default)
```

### GetChatTurnAsync(id)

What the chat's running turn has done so far

Parameters:

- `id`: The id.

```csharp
Task<M.ChatTurn> GetChatTurnAsync(string id, CancellationToken cancellationToken = default)
```

### GetComfyUIAsync()

The connected ComfyUI and what a check finds on it (Admin)

The check reads ComfyUI's /system_stats and /object_info. When it fails, error says why and info is left out.

```csharp
Task<M.ComfyUIStatus> GetComfyUIAsync(CancellationToken cancellationToken = default)
```

### GetCommunityRatingsAsync()

Everyone's ratings of the models here, from hardware like this computer's and overall

Empty unless `community_ratings` is on. The public summary is downloaded at most once a day; when that fails, the last one is used and `error` says why.

```csharp
Task<M.CommunityRatings> GetCommunityRatingsAsync(CancellationToken cancellationToken = default)
```

### GetConversationSummaryAsync(id)

A chat's auto-compact summary (#342)

What the model sees in place of the chat's older messages, through which message. Every message stays saved.

Parameters:

- `id`: The id.

```csharp
Task<M.ConversationSummary> GetConversationSummaryAsync(string id, CancellationToken cancellationToken = default)
```

### GetDashboardAsync(range)

What Toskar did over a range of days (#344)

Counts and speeds from the daily counts, never what was asked: requests by where they came from, how many stayed on the person's own computers, and the models, apps and automations behind them. Admins only (contract 1.187).

Parameters:

- `range`: How many days, today included; 30d when absent

```csharp
Task<M.Dashboard> GetDashboardAsync(string? range = null, CancellationToken cancellationToken = default)
```

### GetDependenciesAsync()

The programs Toskar installs for features, and how each is kept up to date (#1564)

llama.cpp, stable-diffusion.cpp, Kitten TTS, and reolink-cli, each with its installed version, how it updates (automatic, with_toskar, or bundled), its state, and when Toskar last checked and updated it while running. automatic_updates is the `dependency_updates` setting; forced_off says TOSKAR_RUNTIME_UPDATES=off turns updates off. Admins only (contract 1.144).

```csharp
Task<M.Dependencies> GetDependenciesAsync(CancellationToken cancellationToken = default)
```

### GetDevicePairingAsync()

Whether a phone has connected with the code shown

```csharp
Task<M.DevicePairing> GetDevicePairingAsync(CancellationToken cancellationToken = default)
```

### GetDeviceTokenAsync()

This computer's device token for Toskar's relay, from anywhere (yeixio/toskar-apps#451)

Answers {token}: the device token GET /remote-access/route also gives, so a paired device away from home gets the newer one after the computer renews, without coming home (contract 1.99). A paired device's key may ask through the remote listener too; the route secret stays home-only. The device token only looks the route's record up and can't open the computer's tunnel. Empty with an organization's relay, or before the relay has made one.

```csharp
Task<M.DeviceToken> GetDeviceTokenAsync(CancellationToken cancellationToken = default)
```

### GetExternalServerAsync()

The OpenAI-compatible server whose models can be chosen for a chat, and the models it offers

```csharp
Task<M.ExternalServer> GetExternalServerAsync(CancellationToken cancellationToken = default)
```

### GetFirstAnswersAsync(days)

How long answers took to start, by app, cold or warm

Chat runs that reached a first token, grouped by the app that asked (the chat request's client) and by whether a model had to load first. Automations are left out.

Parameters:

- `days`: How many days back to look; 7 by default, 90 at most.

```csharp
Task<M.FirstAnswers> GetFirstAnswersAsync(long? days = null, CancellationToken cancellationToken = default)
```

### GetGPUSetupAsync()

What this computer still needs for Toskar to use its GPU

The graphics card found and each missing piece, most basic first, with a fix written for this computer: the Vulkan loader or drivers, permission to open the card's render device, NVIDIA's driver, a Windows card's driver, or the CPU-only llama.cpp build. No problems when the GPU is ready, when there is no GPU, and on macOS.

```csharp
Task<M.GPUSetup> GetGPUSetupAsync(CancellationToken cancellationToken = default)
```

### GetHardwareAsync()

Local hardware inventory

```csharp
Task<JsonObject> GetHardwareAsync(CancellationToken cancellationToken = default)
```

### GetHealthAsync()

Health check

```csharp
Task<M.HealthResponse> GetHealthAsync(CancellationToken cancellationToken = default)
```

### GetImageSetupAsync()

What image generation has installed, the models on offer, and any setup in progress

```csharp
Task<M.ImageSetup> GetImageSetupAsync(CancellationToken cancellationToken = default)
```

### GetImportSuggestionsAsync()

The person's latest look through their imported chats for things to remember (#1578)

```csharp
Task<M.MemorySuggestions> GetImportSuggestionsAsync(CancellationToken cancellationToken = default)
```

### GetKnowledgeContentAsync(id)

The text of a pasted or uploaded source

Parameters:

- `id`: The id.

```csharp
Task<M.SourceText> GetKnowledgeContentAsync(string id, CancellationToken cancellationToken = default)
```

### GetKnowledgeSourceAsync(id)

One source

Parameters:

- `id`: The id.

```csharp
Task<M.KnowledgeSource> GetKnowledgeSourceAsync(string id, CancellationToken cancellationToken = default)
```

### GetLastStopAsync()

Whether Toskar stopped unexpectedly before this start (#1661)

stop has what the log said last, scrubbed as a report is: after a crash with its trace, or after something else ended Toskar, such as the system running out of memory. It's left out after a stop that was asked for, and when the computer itself restarted. On Windows only a crash is noticed. It stays until it's dismissed. Admins only (contract 1.171).

```csharp
Task<M.LastStop> GetLastStopAsync(CancellationToken cancellationToken = default)
```

### GetLicenseAsync()

Toskar Pro's trial or Unlock, as its desktop app last said

Core on its own has no license (`kind` empty) and nothing is limited. The Toskar Pro desktop app from the Mac App Store or the Microsoft Store sets a 14-day trial, unlocked, or ended (yeixio/toskar-apps#336). While `limited`, installing models, creating automations, and adding people answer 403 `UNLOCK_REQUIRED`; what's set up keeps working.

```csharp
Task<M.License> GetLicenseAsync(CancellationToken cancellationToken = default)
```

### GetLogAsync(name, tailBytes)

Read a log file tail

Parameters:

- `name`: The name.
- `tailBytes`: The tailBytes.

```csharp
Task<M.LogContent> GetLogAsync(string name, long? tailBytes = null, CancellationToken cancellationToken = default)
```

### GetMCPPromptAsync(id, name, body)

Fill a prompt; returns its text

Parameters:

- `id`: The id.
- `name`: The name.
- `body`: The request.

```csharp
Task GetMCPPromptAsync(string id, string name, M.GetMCPPromptRequest? body = null, CancellationToken cancellationToken = default)
```

### GetMCPServerAsync(id)

One tool source

Parameters:

- `id`: The id.

```csharp
Task GetMCPServerAsync(string id, CancellationToken cancellationToken = default)
```

### GetMeAsync()

Who the request is from (#206)

The person, their role, and how Toskar knows. A request from this computer is the Owner's; one with an API key is its person's.

```csharp
Task<M.Me> GetMeAsync(CancellationToken cancellationToken = default)
```

### GetMemoryLearningAsync()

Learn from conversations: the person's switch and what was learned (#1371)

```csharp
Task<M.MemoryLearning> GetMemoryLearningAsync(CancellationToken cancellationToken = default)
```

### GetModelPlacementAsync(id)

Which computers can run an installed model

Parameters:

- `id`: The id.

```csharp
Task<M.ModelPlacement> GetModelPlacementAsync(string id, CancellationToken cancellationToken = default)
```

### GetModelRatingAsync(id)

This person's rating of a model, and exactly what sharing it would send

Parameters:

- `id`: The id.

```csharp
Task<M.ModelRating> GetModelRatingAsync(string id, CancellationToken cancellationToken = default)
```

### GetMoveAsync()

This computer's part in moving Toskar to a new computer (Admin)

```csharp
Task<M.MoveStatus> GetMoveAsync(CancellationToken cancellationToken = default)
```

### GetNetworkAsync()

This computer's network, its Bifrost address and fingerprint, and the computers it trusts

```csharp
Task<M.NetworkStatus> GetNetworkAsync(CancellationToken cancellationToken = default)
```

### GetNewsAsync(language)

The AI news from toskar.ai

New open models, runtime releases, and AI labs' announcements, a few lines each, from https://toskar.ai/news.json (#750). Read when asked, at most every six hours, and kept in the data folder so it shows offline; each read is listed in What left this computer as `news`. With the `ai_news` setting off, nothing is read and `enabled` is false. Members and Admins.

Parameters:

- `language`: The App language to show the news in, such as fr (contract 1.196). The main model on this computer translates the newest 30 items in the background; ask again while `translation` is working. A language the app doesn't have is English.

```csharp
Task<M.News> GetNewsAsync(string? language = null, CancellationToken cancellationToken = default)
```

### GetNextApiTLSAsync()

The certificate that replaces one naming the computer (#1263)

Certificates made before #1263 carry the computer's name, which the remote listener and the relay show anyone. Toskar replaces such a certificate once every phone used in the last 30 days has asked for this one (or after 30 days). A phone saves the fingerprint and accepts the switch instead of warning that the computer changed. The fingerprint is empty when no switch is coming.

```csharp
Task<M.NextTLSInfo> GetNextApiTLSAsync(CancellationToken cancellationToken = default)
```

### GetNotificationAsync(id)

One notification with each channel's delivery

Parameters:

- `id`: The id.

```csharp
Task<M.Notification> GetNotificationAsync(string id, CancellationToken cancellationToken = default)
```

### GetNotificationDestinationAsync(id)

One destination

Parameters:

- `id`: The id.

```csharp
Task<M.NotificationDestination> GetNotificationDestinationAsync(string id, CancellationToken cancellationToken = default)
```

### GetOIDCAsync()

Whether sign-in with an OpenID Connect provider is offered (#206)

```csharp
Task<M.OIDCInfo> GetOIDCAsync(CancellationToken cancellationToken = default)
```

### GetOwnAvatarAsync()

Your own voice chat avatar

The picture voice chat shows when voice_avatar is "own" (#1477, contract 1.138), as cleaned SVG. Parts with the ids body, eye-left, eye-right and mouth move; mouth-open, when there is one, shows while the mouth is open.

```csharp
Task<byte[]> GetOwnAvatarAsync(CancellationToken cancellationToken = default)
```

### GetOwnThinkingSoundAsync()

Your own thinking sound

The sound voice chat, the phone, the car and the door play in place of the bubbles while an answer is on its way (#1484, contract 1.137), as a 24 kHz mono WAV.

```csharp
Task<byte[]> GetOwnThinkingSoundAsync(CancellationToken cancellationToken = default)
```

### GetPageFrameAsync(token)

What a page's frame loads

The address in a ToolPage's frame, good for ten minutes (#587, contract 1.216). Needs no key, since a frame can't send one: the address is the proof. The page is its source's code. Its Content-Security-Policy gives it an origin of its own and lets it reach only the websites its source names, never Toskar.

Parameters:

- `token`: The token.

```csharp
Task<byte[]> GetPageFrameAsync(string token, CancellationToken cancellationToken = default)
```

### GetPersonalizationAsync()

How the person likes answers

```csharp
Task<M.PersonalStyle> GetPersonalizationAsync(CancellationToken cancellationToken = default)
```

### GetPersonAsync(id)

One person (#592)

Parameters:

- `id`: The id.

```csharp
Task<M.Person> GetPersonAsync(string id, CancellationToken cancellationToken = default)
```

### GetPluginRulesAsync()

Which plugins may run on this computer (#587, contract 1.215)

```csharp
Task<M.PluginRules> GetPluginRulesAsync(CancellationToken cancellationToken = default)
```

### GetPortalAsync(id)

One chat portal (#205)

Parameters:

- `id`: The id.

```csharp
Task<M.Portal> GetPortalAsync(string id, CancellationToken cancellationToken = default)
```

### GetPortalPageAsync(slug)

What a portal's page shows (#205)

Its name, access, language, and branding, and whether this browser is already its guest. Answers without signing in.

Parameters:

- `slug`: The slug.

```csharp
Task<M.PortalPage> GetPortalPageAsync(string slug, CancellationToken cancellationToken = default)
```

### GetPortalUsageAsync(id)

How much a portal is used (#205)

Visitors who wrote, conversations, and messages they sent, over the last 7 and 30 days.

Parameters:

- `id`: The id.

```csharp
Task<M.PortalUsage> GetPortalUsageAsync(string id, CancellationToken cancellationToken = default)
```

### GetPrivacyAsync()

Run record retention and a 30-day summary of what left this computer

```csharp
Task GetPrivacyAsync(CancellationToken cancellationToken = default)
```

### GetPrivateItemAsync(id)

One private item (#453)

Parameters:

- `id`: The id.

```csharp
Task<M.PrivateItem> GetPrivateItemAsync(string id, CancellationToken cancellationToken = default)
```

### GetPrivateStatusAsync()

Whether your private items are locked (#453)

Private items are encrypted, and only their own person reads them, whatever anyone's role. Members and up, from a browser or a phone; a key made in API Access is refused with KEY_NOT_PRIVATE (contract 1.188).

```csharp
Task<M.PrivateStatus> GetPrivateStatusAsync(CancellationToken cancellationToken = default)
```

### GetProfileAsync(id)

One profile

Parameters:

- `id`: The id.

```csharp
Task<JsonObject> GetProfileAsync(string id, CancellationToken cancellationToken = default)
```

### GetProfilePinsAsync()

The profiles each pinnable role is kept to (#345)

```csharp
Task<M.ProfilePins> GetProfilePinsAsync(CancellationToken cancellationToken = default)
```

### GetProjectAsync(id)

One project

Parameters:

- `id`: The id.

```csharp
Task<M.Project> GetProjectAsync(string id, CancellationToken cancellationToken = default)
```

### GetProjectChatAsync(id, chat)

Read a chat in a project

Its title and what was said, without files or steps. Only its own person can go on with it.

Parameters:

- `id`: The id.
- `chat`: The chat.

```csharp
Task<M.ProjectChatView> GetProjectChatAsync(string id, string chat, CancellationToken cancellationToken = default)
```

### GetPromptCacheAsync(days)

How much of chats' later turns each model read from its prompt cache

Per model, the prompt and cached tokens of chat turns after a chat's first, where the model ran on this computer and was already running (#838). Automations are left out.

Parameters:

- `days`: How many days back to look; 7 by default, 90 at most.

```csharp
Task<M.PromptCache> GetPromptCacheAsync(long? days = null, CancellationToken cancellationToken = default)
```

### GetPushStatusAsync()

Push to the Toskar app on this device (#460)

What a paired phone or tablet needs to register with the push relay (the relay and this computer's key, which the relay seals into the device's handle), and whether this device has registered. See docs/push.md.

```csharp
Task<M.PushStatus> GetPushStatusAsync(CancellationToken cancellationToken = default)
```

### GetQuietHoursAsync()

Quiet hours

```csharp
Task<M.QuietHours> GetQuietHoursAsync(CancellationToken cancellationToken = default)
```

### GetRemoteAccessAsync()

Access from anywhere's setting and its listener (#456)

enabled, port, address (a forwarded address, when set), listening (the address it listens on) or error, port_mapping, mapped and mapped_by (pcp, nat-pmp, or upnp) for the router port it opened, map_error, ipv6, reachable (direct, ipv6, manual, relay, or none) with reason (off, not_listening, carrier_nat, or no_port), relay (name, state: no_token, ended (contract 1.41: the token ran out with nothing to renew it, so it isn't sent; a new one takes over within a minute), connecting, connected, or error, and error, its code) while the relay client runs, and check, the last outside check (#546, contract 1.28): at, relay and direct (each way in with address, ok, reason, and ms), tried, and error when the last attempt didn't reach the relay (CHECK_UNSUPPORTED, CHECK_TOO_SOON, NO_TOKEN, RELAY_UNREACHABLE). With Toskar's relay, subscription (#639, contract 1.38): state (none, pending, active, or ended; contract 1.41: ended also when the token from the app's store or a subscription ran out, with expires the day it did), store (stripe when bought here in Settings, app when bought in the Toskar app), expires, open (whether Toskar's relay takes new subscriptions now, when known), checkout (the open checkout's page while pending), error (the last exchange's code when it didn't reach the relay), and in_app_only (contract 1.39: this copy is the Mac App Store's, which neither sells nor manages it; the Toskar app on a phone or tablet does), relay, the relay it's for when that isn't Toskar's own, such as a developer's (#1266), and prices, what the checkout charges for monthly and yearly (amount in the currency's major unit, and currency), from billing once it has answered (#1257). Set it with PATCH /api/v1/settings: remote_access_enabled, remote_access_port, remote_access_address, remote_access_port_mapping, remote_access_relay (an organization's relay, empty for Toskar's), and remote_access_relay_secret (its enrollment secret; write-only, empty clears it).

```csharp
Task GetRemoteAccessAsync(CancellationToken cancellationToken = default)
```

### GetReportAsync(lastStop)

What a problem report sends, scrubbed

Versions and the kind of computer, and for an Admin Core's last 40 warnings and errors. Email addresses, keys, tokens, home folder names, the computer's name, and internet addresses are taken out first. Members and paired devices may call it.

Parameters:

- `lastStop`: true for the log from before Toskar last stopped unexpectedly, with a crash's trace, in place of the latest warnings and errors (#1661, contract 1.171). Admins only.

```csharp
Task<M.DiagnosticsReport> GetReportAsync(bool? lastStop = null, CancellationToken cancellationToken = default)
```

### GetRestoreStatusAsync()

The backup waiting to be restored at Toskar's next start (Admin)

```csharp
Task<M.RestoreStatus> GetRestoreStatusAsync(CancellationToken cancellationToken = default)
```

### GetRouteSecretAsync()

The route secret, for a paired device on the home network (#456)

route_secret (base64url, 32 bytes), route_id, relay (the relay this computer uses away from home), and token, the computer's current token for Toskar's relay when it has one (contract 1.27), so each paired device can look it up away from home. Given only on the home network, never through the remote listener; pairing (POST /api/v1/devices/pair) returns them too.

```csharp
Task<M.DeviceRoute> GetRouteSecretAsync(CancellationToken cancellationToken = default)
```

### GetRunAsync(id)

One run trace

Parameters:

- `id`: The id.

```csharp
Task GetRunAsync(string id, CancellationToken cancellationToken = default)
```

### GetRuntimeHistoryAsync()

The daemon's memory and goroutines now and over the last day

Sampled every five minutes and kept for a day, so a slow leak shows on the Diagnostics page. Resets when the daemon restarts.

```csharp
Task<M.RuntimeHistory> GetRuntimeHistoryAsync(CancellationToken cancellationToken = default)
```

### GetSettingsAsync()

Get settings

```csharp
Task<JsonObject> GetSettingsAsync(CancellationToken cancellationToken = default)
```

### GetSharedChatAsync(token)

A shared chat's page, for anyone on the network with the link (#1585)

Needs no sign-in; the link is the proof. Not reachable from outside the home network. Each opening from another computer is recorded in what left this computer (kind shared_chat).

Parameters:

- `token`: The token.

```csharp
Task<M.SharedChat> GetSharedChatAsync(string token, CancellationToken cancellationToken = default)
```

### GetSourceAsync()

AGPL corresponding-source offer

```csharp
Task<M.SourceOffer> GetSourceAsync(CancellationToken cancellationToken = default)
```

### GetSwarmAsync(id)

One swarm

With its agents, their status, and what they're waiting on.

Parameters:

- `id`: The id.

```csharp
Task<M.Swarm> GetSwarmAsync(string id, CancellationToken cancellationToken = default)
```

### GetTaskAsync(id)

One task

Parameters:

- `id`: The id.

```csharp
Task<M.ToskarTask> GetTaskAsync(string id, CancellationToken cancellationToken = default)
```

### GetToolAccessAsync()

Who gets each connected source's tools (Admin)

A source not listed is everyone's. Sources are webapi:<id>, mcp:<id> and, for a knowledge source, knowledge:<id>.

```csharp
Task<M.ToolAccessList> GetToolAccessAsync(CancellationToken cancellationToken = default)
```

### GetToolPageAsync(id, page)

A page a tool answered with, to show in a frame

One of a message's meta.pages (#587, contract 1.216). It holds the page's address and what its tool was asked and answered, which the page is told over MCP Apps (2026-01-26). The page is read from its source each time, so a source that's gone or can't start has none.

Parameters:

- `id`: The id.
- `page`: The page.

```csharp
Task<M.ToolPage> GetToolPageAsync(string id, string page, CancellationToken cancellationToken = default)
```

### GetTopicAttemptsAsync(id, days)

A profile's off-topic attempts (#345)

What an Enforce profile held, or whose answer it replaced, over the last days (30 by default, up to 365), kept as run records are.

Parameters:

- `id`: The id.
- `days`: The days.

```csharp
Task GetTopicAttemptsAsync(string id, long? days = null, CancellationToken cancellationToken = default)
```

### GetTrainingJobAsync(id)

One training job

Parameters:

- `id`: The id.

```csharp
Task<M.TrainingJob> GetTrainingJobAsync(string id, CancellationToken cancellationToken = default)
```

### GetUpdatesAsync()

Whether a newer Toskar is out, from the daily check of toskar.ai

Release builds installed from a download check https://toskar.ai/releases/latest.json once a day, while the `update_check` setting is on. The App Store edition, the copy the desktop app runs (`TOSKAR_UPDATE_CHECK=off`), and development builds don't check, and say `supported` false.

```csharp
Task<M.UpdateStatus> GetUpdatesAsync(CancellationToken cancellationToken = default)
```

### GetVersionAsync()

Application version

```csharp
Task<M.VersionResponse> GetVersionAsync(CancellationToken cancellationToken = default)
```

### GetVideoSetupAsync()

What video generation has installed, the models on offer, and any setup in progress

```csharp
Task<M.ImageSetup> GetVideoSetupAsync(CancellationToken cancellationToken = default)
```

### HandBackChatBrowserAsync(id, body)

Hand the page back to Toskar

Toskar reads the page again and goes on. It also answers browser.handover, the tool Toskar asks for help with (contract 1.177).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.BrowserView> HandBackChatBrowserAsync(string id, M.HandBackChatBrowserRequest? body = null, CancellationToken cancellationToken = default)
```

### ImportChatsAsync(body, preview, chats, projectId, projects)

Import chats from ChatGPT, Claude, or Open WebUI (#1359)

The body is the export file itself, ChatGPT's or Claude's .zip (or the conversations.json in it) or Open WebUI's .json, up to 4 GB. It's read on this computer. With preview=true it answers with what's in it and saves nothing. Otherwise it saves the chats at the indices the preview gave (chats, comma-separated; all when empty) as the caller's own, with their dates, marked with imported_from, in project_id when given (contract 1.145).

Parameters:

- `body`: The request.
- `preview`: The preview.
- `chats`: Comma-separated indices from the preview
- `projectId`: The projectId.
- `projects`: Make the export's projects the caller's, reusing one with the same name; chats the export puts in a project go in it unless project_id names another (#1578, contract 1.155)

```csharp
Task<JsonNode?> ImportChatsAsync(byte[] body, bool? preview = null, string? chats = null, string? projectId = null, bool? projects = null, CancellationToken cancellationToken = default)
```

### ImportModelAsync(body, filename, displayName, id)

Add a model from a GGUF file

A path on this computer as JSON, copied into the models folder (the default; progress comes as model.download events) or used in place with in_place, or the file itself as an application/octet-stream body with filename in the query. The header and tensor bounds are checked first (#467).

Parameters:

- `body`: The request.
- `filename`: For an upload, the file's name, ending in .gguf
- `displayName`: The displayName.
- `id`: The id.

```csharp
Task<M.ImportedModel> ImportModelAsync(M.ImportModelRequest body, string? filename = null, string? displayName = null, string? id = null, CancellationToken cancellationToken = default)
```

### InstallCloningAsync()

Install voice cloning (#1319)

Starts installing VoxCPM2 (Apache-2.0) in the background: its program, then the model, about 3 GB; MLX on Apple silicon, PyTorch elsewhere. GET /api/v1/speech/voices shows how it's going. Admins only (contract 1.160).

```csharp
Task<M.VoiceSettings> InstallCloningAsync(CancellationToken cancellationToken = default)
```

### InstallConnectorHelperAsync(id)

Install, update, or repair the program a service runs on this computer, such as a Reolink camera's reolink-cli (#1559)

Downloads the pinned release from its maker, checks it against the checksum Toskar was built with, installs it in Toskar's runtimes folder, and starts what it needs. Answers with the service's status, whose `helper` says how it is now.

Parameters:

- `id`: The id.

```csharp
Task<M.ConnectorStatus> InstallConnectorHelperAsync(string id, CancellationToken cancellationToken = default)
```

### InstallKittenAsync()

Install Kitten TTS 2 mini (#1304)

Starts installing Kitten TTS 2 mini (Apache-2.0) in the background: its program, then its voices. GET /api/v1/speech/voices shows how it's going. Admins only (contract 1.112).

```csharp
Task<M.VoiceSettings> InstallKittenAsync(CancellationToken cancellationToken = default)
```

### InstallModelAsync(id, body, wait, nodeId)

Download a catalog model, here or on a paired computer

Parameters:

- `id`: The id.
- `body`: The request.
- `wait`: The wait.
- `nodeId`: The nodeId.

```csharp
Task<M.ModelInstall> InstallModelAsync(string id, M.InstallModelRequest? body = null, string? wait = null, string? nodeId = null, CancellationToken cancellationToken = default)
```

### InstallModelFromURLAsync(body, wait)

Download a GGUF from a URL, or an MLX model from its Hugging Face repository

Parameters:

- `body`: The request.
- `wait`: true waits for the download to finish

```csharp
Task<M.ModelInstall> InstallModelFromURLAsync(M.InstallFromURLRequest body, string? wait = null, CancellationToken cancellationToken = default)
```

### InstallRuntimeAsync(id)

Install a runtime, such as llamacpp

Parameters:

- `id`: The id.

```csharp
Task<M.RuntimeInstall> InstallRuntimeAsync(string id, CancellationToken cancellationToken = default)
```

### InvitePortalVisitorAsync(id, body)

Invite a visitor to a portal by name (#205)

Answers with the visitor and their one-time link (path /p/<slug>?invite=<token>, good for a week).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.InvitedVisitor> InvitePortalVisitorAsync(string id, M.InvitePortalVisitorRequest body, CancellationToken cancellationToken = default)
```

### JoinNetworkAsync(body)

Join this computer to the network of the computer that made a join token

Verifies the server's key against the fingerprint before proving the token, which never leaves this computer. Safe to repeat; refuses to switch networks while paired.

Parameters:

- `body`: The request.

```csharp
Task<M.JoinResult> JoinNetworkAsync(M.JoinNetworkRequest body, CancellationToken cancellationToken = default)
```

### LeaveNetworkAsync()

Leave the network, telling each paired computer, and forget them all

Models, settings, and this computer's identity stay.

```csharp
Task<M.LeaveResult> LeaveNetworkAsync(CancellationToken cancellationToken = default)
```

### LeaveProjectAsync(id)

Leave a project shared with the caller

The caller's chats move out of it and stay theirs.

Parameters:

- `id`: The id.

```csharp
Task LeaveProjectAsync(string id, CancellationToken cancellationToken = default)
```

### ListAIsAsync()

Specialized AIs

```csharp
Task<List<M.SpecializedAI>> ListAIsAsync(CancellationToken cancellationToken = default)
```

### ListAnimalAlertsAsync()

The cameras that can tell about animals, and each one's alert (#1508)

The connected cameras that say when they notice motion. An alert is an automation with an alert; model is the one that looks at the pictures. Admins only (contract 1.165).

```csharp
Task<M.AnimalAlerts> ListAnimalAlertsAsync(CancellationToken cancellationToken = default)
```

### ListAPIKeysAsync()

API keys, without their secrets

```csharp
Task<List<M.APIKey>> ListAPIKeysAsync(CancellationToken cancellationToken = default)
```

### ListAutomationRunsAsync(id, before, limit)

A page of an automation's runs, newest first

Parameters:

- `id`: The id.
- `before`: The id of the last run already shown; the page starts after it
- `limit`: Runs per page, 1 to 100 (default 20)

```csharp
Task<M.AutomationRunsPage> ListAutomationRunsAsync(string id, string? before = null, long? limit = null, CancellationToken cancellationToken = default)
```

### ListAutomationsAsync()

Automations with their last result

```csharp
Task<List<M.Automation>> ListAutomationsAsync(CancellationToken cancellationToken = default)
```

### ListBenchmarksAsync()

List recent benchmark jobs

```csharp
Task<List<M.BenchmarkJob>> ListBenchmarksAsync(CancellationToken cancellationToken = default)
```

### ListBenchmarkWorkloadsAsync()

List benchmark workload categories

```csharp
Task<List<JsonObject>> ListBenchmarkWorkloadsAsync(CancellationToken cancellationToken = default)
```

### ListCachesAsync()

Caches with their declared policies and sizes

```csharp
Task<List<M.CacheInfo>> ListCachesAsync(CancellationToken cancellationToken = default)
```

### ListCameraMotionsAsync()

The connected cameras that turn, and how (#1476)

Admins only (contract 1.166). A camera that doesn't answer is left out.

```csharp
Task<M.CameraMotions> ListCameraMotionsAsync(CancellationToken cancellationToken = default)
```

### ListComfyWorkflowsAsync()

Saved ComfyUI workflows, without their graphs (Admin)

```csharp
Task<M.ComfyWorkflows> ListComfyWorkflowsAsync(CancellationToken cancellationToken = default)
```

### ListConnectorsAsync()

List connected services and their status. Secret values are never returned.

```csharp
Task<List<M.ConnectorStatus>> ListConnectorsAsync(CancellationToken cancellationToken = default)
```

### ListConversationArtifactsAsync(id)

Files attached to or made in a conversation

Parameters:

- `id`: The id.

```csharp
Task<List<M.Artifact>> ListConversationArtifactsAsync(string id, CancellationToken cancellationToken = default)
```

### ListConversationMessagesAsync(id)

Messages of a conversation, with sources, steps, and files

Parameters:

- `id`: The id.

```csharp
Task<List<M.Message>> ListConversationMessagesAsync(string id, CancellationToken cancellationToken = default)
```

### ListConversationsAsync(projectId, swarmId)

List conversations

Parameters:

- `projectId`: Only the chats in this project (contract 1.87,
- `swarmId`: A swarm's chats: its coordinator's and its agents' (contract 1.88, #1135). Without it, agents' chats are left out.

```csharp
Task<List<M.Conversation>> ListConversationsAsync(string? projectId = null, string? swarmId = null, CancellationToken cancellationToken = default)
```

### ListDataMeaningsAsync(id)

What words mean in a data source, as Toskar saved them

Parameters:

- `id`: The id.

```csharp
Task<List<M.DataMeaning>> ListDataMeaningsAsync(string id, CancellationToken cancellationToken = default)
```

### ListDataMeaningVersionsAsync(id, term)

What a word in a data source meant before, newest first

Parameters:

- `id`: The id.
- `term`: The term.

```csharp
Task<List<M.DataMeaningVersion>> ListDataMeaningVersionsAsync(string id, string? term = null, CancellationToken cancellationToken = default)
```

### ListDevicesAsync(kind)

The connected services' devices, by kind (#586)

Parameters:

- `kind`: The kind.

```csharp
Task ListDevicesAsync(string? kind = null, CancellationToken cancellationToken = default)
```

### ListEgressAsync(conversationId, limit)

What left this computer, newest first

Parameters:

- `conversationId`: The conversationId.
- `limit`: The limit.

```csharp
Task<List<M.EgressRecord>> ListEgressAsync(string? conversationId = null, long? limit = null, CancellationToken cancellationToken = default)
```

### ListExamplesAsync(id)

Training examples and their statistics

Parameters:

- `id`: Specialized AI id

```csharp
Task<M.TrainingExamples> ListExamplesAsync(string id, CancellationToken cancellationToken = default)
```

### ListFeaturesAsync()

Each feature and what it still needs (#1355)

One-step setup's check: every feature (voice, the door, pictures, clips, seeing pictures, knowledge by meaning, automations that use tools, training), whether it works here now, and for each thing it needs what would set it up, or why nothing here can. Admins only (contract 1.119).

```csharp
Task<List<M.Feature>> ListFeaturesAsync(CancellationToken cancellationToken = default)
```

### ListFoldersAsync(path)

The folders in a folder on this computer, for choosing one (#1581, contract 1.154)

Admin only. Lists folders, never files; hidden folders are left out. With no path, the home folder.

Parameters:

- `path`: A full path, or one starting with ~

```csharp
Task<M.FolderList> ListFoldersAsync(string? path = null, CancellationToken cancellationToken = default)
```

### ListJoinTokensAsync()

Join tokens, active and from the last week, without their secrets

```csharp
Task<List<M.JoinToken>> ListJoinTokensAsync(CancellationToken cancellationToken = default)
```

### ListKnowledgeSourcesAsync()

Connected knowledge sources

```csharp
Task<List<M.KnowledgeSource>> ListKnowledgeSourcesAsync(CancellationToken cancellationToken = default)
```

### ListLearnedServicesAsync()

Which connected services the person uses for what, by their own words (#192, contract 1.195)

```csharp
Task<M.LearnedServices> ListLearnedServicesAsync(CancellationToken cancellationToken = default)
```

### ListLiveFiguresAsync()

Live CPU, memory, and GPU figures for this and paired computers

Each computer's figures now, every few seconds over the last hour (every minute when no model is loaded), and per-minute averages over the last day. A figure a computer can't give, such as GPU temperature on a Mac, is left out rather than reported as 0. A paired computer that doesn't answer within 5 seconds is left out.

```csharp
Task<List<M.LiveFigures>> ListLiveFiguresAsync(CancellationToken cancellationToken = default)
```

### ListLogsAsync()

List diagnostic log files

```csharp
Task<List<M.LogFile>> ListLogsAsync(CancellationToken cancellationToken = default)
```

### ListMCPServersAsync()

List MCP tool sources with status, tools, and masked values. Secret values are never returned.

```csharp
Task<List<M.MCPServer>> ListMCPServersAsync(CancellationToken cancellationToken = default)
```

### ListMemoriesAsync()

Memories and the categories they can have

```csharp
Task<M.MemoryList> ListMemoriesAsync(CancellationToken cancellationToken = default)
```

### ListModelLicenseAcceptancesAsync()

Who accepted which model's license terms, and when

Every time someone accepted a catalog model's license terms in Toskar, newest first, kept after the model is removed (#593, contract 1.103). For Admins.

```csharp
Task<List<M.LicenseAcceptance>> ListModelLicenseAcceptancesAsync(CancellationToken cancellationToken = default)
```

### ListModelsAsync()

List catalog and installed models

```csharp
Task<List<M.Model>> ListModelsAsync(CancellationToken cancellationToken = default)
```

### ListMyDevicesAsync()

Your connected devices (#206)

The phones, tablets, and TVs connected as the request's person, whatever their role.

```csharp
Task<List<M.MyDevice>> ListMyDevicesAsync(CancellationToken cancellationToken = default)
```

### ListNodesAsync()

List local and discovered computers

```csharp
Task<List<JsonObject>> ListNodesAsync(CancellationToken cancellationToken = default)
```

### ListNotificationDestinationsAsync()

Email and webhook destinations. Passwords and signing secrets are never returned.

```csharp
Task<List<M.NotificationDestination>> ListNotificationDestinationsAsync(CancellationToken cancellationToken = default)
```

### ListNotificationsAsync(unread, limit, category)

List notifications that were not dismissed, newest first

Parameters:

- `unread`: 1 lists unread notifications only
- `limit`: The limit.
- `category`: automation, approval, model, training, health, or system

```csharp
Task<M.NotificationList> ListNotificationsAsync(string? unread = null, long? limit = null, string? category = null, CancellationToken cancellationToken = default)
```

### ListPeopleAsync(role, disabled)

Everyone who uses this Toskar (Admins and the Owner)

Parameters:

- `role`: Only people with this role (#592).
- `disabled`: true for only disabled people, false for only active ones.

```csharp
Task<List<M.Person>> ListPeopleAsync(string? role = null, bool? disabled = null, CancellationToken cancellationToken = default)
```

### ListPerformanceAsync(sort, order, limit)

List generation performance samples

Parameters:

- `sort`: The sort.
- `order`: The order.
- `limit`: The limit.

```csharp
Task<List<JsonObject>> ListPerformanceAsync(string? sort = null, string? order = null, long? limit = null, CancellationToken cancellationToken = default)
```

### ListPortalConversationsAsync(id)

A portal's visitors' conversations (#205)

Newest first, for Admins. A Members only portal's chats are each Member's own, so they aren't here.

Parameters:

- `id`: The id.

```csharp
Task<List<M.PortalConversation>> ListPortalConversationsAsync(string id, CancellationToken cancellationToken = default)
```

### ListPortalMessagesAsync(id, cid)

One visitor's conversation, to read (#205)

Parameters:

- `id`: The id.
- `cid`: The cid.

```csharp
Task<List<M.PortalMessage>> ListPortalMessagesAsync(string id, string cid, CancellationToken cancellationToken = default)
```

### ListPortalsAsync()

Chat portals (#205)

Every portal, for Admins and the Owner.

```csharp
Task<List<M.Portal>> ListPortalsAsync(CancellationToken cancellationToken = default)
```

### ListPortalVisitorsAsync(id)

A portal's invited visitors (#205)

Parameters:

- `id`: The id.

```csharp
Task<List<M.Person>> ListPortalVisitorsAsync(string id, CancellationToken cancellationToken = default)
```

### ListPrivateItemsAsync()

Your private items, pinned first, then what changed last (#453)

```csharp
Task<List<M.PrivateItem>> ListPrivateItemsAsync(CancellationToken cancellationToken = default)
```

### ListProfilesAsync()

List AI profiles

```csharp
Task<List<JsonObject>> ListProfilesAsync(CancellationToken cancellationToken = default)
```

### ListProjectChatsAsync(id)

Every person's chats in a project

Newest first, for anyone in the project (contract 1.174,

Parameters:

- `id`: The id.

```csharp
Task<List<M.ProjectChat>> ListProjectChatsAsync(string id, CancellationToken cancellationToken = default)
```

### ListProjectMembersAsync(id)

Who a project can be shared with

Every Member, Admin, and the Owner but the caller, with the access each has now, empty for none. For the person who made the project (contract 1.174,

Parameters:

- `id`: The id.

```csharp
Task<List<M.ProjectMember>> ListProjectMembersAsync(string id, CancellationToken cancellationToken = default)
```

### ListProjectsAsync()

The caller's projects

Newest activity first, with how many chats each has (contract 1.87,

```csharp
Task<List<M.Project>> ListProjectsAsync(CancellationToken cancellationToken = default)
```

### ListRunningModelsAsync()

Loaded model instances on this and paired computers

```csharp
Task<List<M.RunningModelView>> ListRunningModelsAsync(CancellationToken cancellationToken = default)
```

### ListRunsAsync(conversationId, limit)

Recent run traces, newest first

Parameters:

- `conversationId`: The conversationId.
- `limit`: The limit.

```csharp
Task ListRunsAsync(string? conversationId = null, long? limit = null, CancellationToken cancellationToken = default)
```

### ListRuntimesAsync()

Runtimes and whether each is installed

```csharp
Task<List<M.RuntimeInfo>> ListRuntimesAsync(CancellationToken cancellationToken = default)
```

### ListSharedBenchmarksAsync()

The benchmarks shared with the community from this computer

Newest first, each with exactly what was sent (contract 1.194, #964). Admins only.

```csharp
Task<List<M.SharedBenchmark>> ListSharedBenchmarksAsync(CancellationToken cancellationToken = default)
```

### ListSharedChatsAsync()

The caller's chats that are shared now, newest first (#1824, contract 1.221)

```csharp
Task<List<M.SharedChatLink>> ListSharedChatsAsync(CancellationToken cancellationToken = default)
```

### ListSharedListsAsync()

The shared lists

Every list with its items, the shopping list first. Every Member and up reads and changes all of them (contract 1.175,

```csharp
Task<List<M.SharedList>> ListSharedListsAsync(CancellationToken cancellationToken = default)
```

### ListSwarmsAsync(projectId)

The caller's swarms

Newest first (contract 1.88,

Parameters:

- `projectId`: Only this project's swarms.

```csharp
Task<List<M.Swarm>> ListSwarmsAsync(string? projectId = null, CancellationToken cancellationToken = default)
```

### ListTasksAsync()

Recent tasks

```csharp
Task<List<M.ToskarTask>> ListTasksAsync(CancellationToken cancellationToken = default)
```

### ListToolRunsAsync(toolId, conversationId, limit)

Audited tool calls, newest first; records expire with run records

Parameters:

- `toolId`: The toolId.
- `conversationId`: The conversationId.
- `limit`: The limit.

```csharp
Task<List<M.ToolRun>> ListToolRunsAsync(string? toolId = null, string? conversationId = null, long? limit = null, CancellationToken cancellationToken = default)
```

### ListToolsAsync()

Every tool's descriptor, with whether it is on, its health, and the profiles that allow it

```csharp
Task<List<M.ToolDescriptor>> ListToolsAsync(CancellationToken cancellationToken = default)
```

### ListTrainingJobsAsync(aiId)

Training jobs

Parameters:

- `aiId`: The aiId.

```csharp
Task<List<M.TrainingJob>> ListTrainingJobsAsync(string? aiId = null, CancellationToken cancellationToken = default)
```

### ListWebAPIsAsync()

Web APIs turned into tools, with their operations (#1139); Admin

```csharp
Task<M.WebAPIList> ListWebAPIsAsync(CancellationToken cancellationToken = default)
```

### LockPrivateAsync()

Lock your private items now, on every device (#453)

```csharp
Task<M.PrivateStatus> LockPrivateAsync(CancellationToken cancellationToken = default)
```

### MakeAutomationHookAsync(id)

Make a webhook trigger's link

Returns a new token, the only time it's shown; only its hash is kept. The old link stops working.

Parameters:

- `id`: The id.

```csharp
Task<M.HookLink> MakeAutomationHookAsync(string id, CancellationToken cancellationToken = default)
```

### ManageSubscriptionAsync()

The billing page for the subscription bought here (#639)

Answers {url}, Stripe's billing page for the subscription bought in Settings: change the card, download receipts, cancel. Admins only. 409 SUBSCRIPTION_IN_APP_ONLY in the Mac App Store's copy; 404 SUBSCRIPTION_NONE when none was bought here (one bought in the Toskar app is managed in the device's store); 502 BILLING_UNAVAILABLE.

```csharp
Task ManageSubscriptionAsync(CancellationToken cancellationToken = default)
```

### MarkNotificationsReadAsync(body)

Mark notifications read; no ids marks all of them

Parameters:

- `body`: The request.

```csharp
Task MarkNotificationsReadAsync(M.MarkNotificationsReadRequest? body = null, CancellationToken cancellationToken = default)
```

### MarkOnTopicAsync(id, aid)

Mark an off-topic attempt as on topic (#345)

Adds its message to the profile's example questions and forgets the attempts with that message.

Parameters:

- `id`: The id.
- `aid`: The aid.

```csharp
Task MarkOnTopicAsync(string id, string aid, CancellationToken cancellationToken = default)
```

### McpGalleryAsync(redirectBase)

Gallery entries, with programs that are missing and sources already added

Parameters:

- `redirectBase`: The address the browser reaches Toskar at, for the redirect_uri of an entry whose sign-in needs an app of your own (contract 1.168)

```csharp
Task McpGalleryAsync(string? redirectBase = null, CancellationToken cancellationToken = default)
```

### McpImportCandidatesAsync()

MCP servers set up in other apps on this computer, with secret values hidden

```csharp
Task McpImportCandidatesAsync(CancellationToken cancellationToken = default)
```

### McpOAuthCallbackAsync()

Where a tool source's sign-in returns; shows a page that says how it went

```csharp
Task McpOAuthCallbackAsync(CancellationToken cancellationToken = default)
```

### McpServerAsync(body)

Toskar's MCP server (Streamable HTTP, JSON-RPC). Tools ask_local_ai, list_local_models, search_my_knowledge, run_swarm.

Checked like /v1. A request with an Origin header from another site is refused. run_swarm ({prompt, mode?, profile?}) runs a question swarm and returns its answer and the coordinator chat's id and link, /chat?c=<id>; it needs the member role (#1135, contract 1.88).

Parameters:

- `body`: The request.

```csharp
Task McpServerAsync(JsonObject? body = null, CancellationToken cancellationToken = default)
```

### McpServerDeleteAsync()

End an MCP session

```csharp
Task McpServerDeleteAsync(CancellationToken cancellationToken = default)
```

### McpServerGetAsync()

Not supported; the server does not open a stream

```csharp
Task McpServerGetAsync(CancellationToken cancellationToken = default)
```

### McpServerLogsAsync(id)

Recent log lines of a tool source

Parameters:

- `id`: The id.

```csharp
Task McpServerLogsAsync(string id, CancellationToken cancellationToken = default)
```

### McpServerPromptsAsync(id)

The tool source's ready-made prompts

Parameters:

- `id`: The id.

```csharp
Task McpServerPromptsAsync(string id, CancellationToken cancellationToken = default)
```

### McpServerResourcesAsync(id)

The tool source's resources

Parameters:

- `id`: The id.

```csharp
Task McpServerResourcesAsync(string id, CancellationToken cancellationToken = default)
```

### McpShareAsync()

The address and command other apps use to reach Toskar's MCP server

```csharp
Task McpShareAsync(CancellationToken cancellationToken = default)
```

### ModelsFitAsync()

How well each catalog model fits this computer

```csharp
Task<List<M.ModelsFit>> ModelsFitAsync(CancellationToken cancellationToken = default)
```

### ModelStoreAsync()

The model store's front page for this computer

Shelves of models: Hugging Face's rankings, left out what doesn't run here, and the models tested with Toskar. Reads from Hugging Face, kept for an hour; without it, live is false and only tested models are there (#593, contract 1.79).

```csharp
Task<M.ModelStore> ModelStoreAsync(CancellationToken cancellationToken = default)
```

### MoveCameraAsync(body)

Turn a camera a step or to a saved position, save or remove a position, or have it follow what it sees (#1476)

Admins only (contract 1.166). A step turns the camera for half a second, and always stops it.

Parameters:

- `body`: The request.

```csharp
Task MoveCameraAsync(M.CameraMoveInput body, CancellationToken cancellationToken = default)
```

### MoveSubscriptionAsync()

Move the subscription bought here onto this computer (#1257)

When the relay says the Stripe subscription bought here is tied to another route (subscription.error SUBSCRIPTION_IN_USE), as after restoring this computer's data on a new one, this moves it here. Toskar sends the relay the token it kept, which may be the old route's; without one, the relay moves it only once the old route has been quiet for 3 days. Turns access from anywhere on. Admins only. 404 SUBSCRIPTION_NONE; 409 SUBSCRIPTION_OWN_RELAY; 403 MOVE_NEEDS_COMPUTER; 429 MOVE_TOO_SOON; 502 MOVE_FAILED or RELAY_UNREACHABLE.

```csharp
Task MoveSubscriptionAsync(CancellationToken cancellationToken = default)
```

### MyCarAvatarAsync()

Your own avatar as the car shows it (apps

CarPlay can't draw SVG, so the computer draws your own avatar's loops for its voice screen: 10 frames while listening, 8 while thinking and 6 while answering, each a 240-pixel PNG in base64, posed as the phone poses it. Paired devices may use it (contract 1.141).

```csharp
Task<M.CarAvatar> MyCarAvatarAsync(CancellationToken cancellationToken = default)
```

### OidcCallbackAsync(state, code)

Where the provider sends people back (#206)

Checks the state against this browser's cookie, swaps the code for an ID token and checks it, signs the browser in, and redirects to the path it started from. A failure redirects to /?oidc_error= failed, refused, disabled, or unavailable.

Parameters:

- `state`: The state.
- `code`: The code.

```csharp
Task OidcCallbackAsync(string? state = null, string? code = null, CancellationToken cancellationToken = default)
```

### OllamaChatAsync()

Ollama-compatible chat

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Answered through /v1/chat/completions, so Auto and profiles behave the same. Streams a JSON object per line unless stream is false. Images, format (json or a JSON schema), think, and options (temperature, top_p, top_k, min_p, seed, num_predict, stop) are passed on; an app's tools reach the model on raw:<model>. A model name's :latest is ignored.

```csharp
Task<byte[]> OllamaChatAsync(CancellationToken cancellationToken = default)
```

### OllamaCopyAsync()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```csharp
Task<JsonObject> OllamaCopyAsync(CancellationToken cancellationToken = default)
```

### OllamaCreateAsync()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```csharp
Task<JsonObject> OllamaCreateAsync(CancellationToken cancellationToken = default)
```

### OllamaDeleteAsync()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```csharp
Task<JsonObject> OllamaDeleteAsync(CancellationToken cancellationToken = default)
```

### OllamaEmbedAsync()

Ollama-compatible embeddings

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Embeds input (a string or strings) with the embedding model knowledge uses; /api/embeddings takes the older prompt and answers {embedding}. With none installed it answers 400.

```csharp
Task<JsonObject> OllamaEmbedAsync(CancellationToken cancellationToken = default)
```

### OllamaEmbeddingsAsync()

Ollama-compatible embeddings, older form

Ollama's API (#1356, contract 1.120). One prompt, answered as {embedding}, with the embedding model /api/embed uses.

```csharp
Task<JsonObject> OllamaEmbeddingsAsync(CancellationToken cancellationToken = default)
```

### OllamaGenerateAsync()

Ollama-compatible completion

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. A prompt with an optional system prompt and images, answered as /api/chat answers; an empty prompt answers done_reason load.

```csharp
Task<byte[]> OllamaGenerateAsync(CancellationToken cancellationToken = default)
```

### OllamaPsAsync()

Ollama-compatible running models

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Toskar starts and stops models itself, so the list is empty.

```csharp
Task<JsonObject> OllamaPsAsync(CancellationToken cancellationToken = default)
```

### OllamaPullAsync()

Ollama model management

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Downloads nothing: a name /api/tags lists answers status success, and any other answers 404, with the names to pick from in its error (#1463).

```csharp
Task<JsonObject> OllamaPullAsync(CancellationToken cancellationToken = default)
```

### OllamaPushAsync()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```csharp
Task<JsonObject> OllamaPushAsync(CancellationToken cancellationToken = default)
```

### OllamaShowAsync()

Ollama-compatible model details

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Capabilities are completion and vision for auto and profiles, and completion and tools for raw: and swarm: models; an unknown model answers 404.

```csharp
Task<JsonObject> OllamaShowAsync(CancellationToken cancellationToken = default)
```

### OllamaTagsAsync()

Ollama-compatible model list

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Lists auto, each profile, and what else the key may ask for, as /v1/models does.

```csharp
Task<JsonObject> OllamaTagsAsync(CancellationToken cancellationToken = default)
```

### OllamaVersionAsync()

Ollama API version

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. The Ollama API version these endpoints follow.

```csharp
Task<JsonObject> OllamaVersionAsync(CancellationToken cancellationToken = default)
```

### OpenaiChatCompletionsAsync(body)

OpenAI-compatible chat completions

temperature and max_tokens apply to the calls that write the answer (#70). The toskar object asks for memory, knowledge, tools, effort, and placement, within what the API key allows. yggdrasil, its name from before the rename, works too; toskar wins when both are sent. Responses carry the answer's extension fields under both names.

Parameters:

- `body`: The request.

```csharp
Task<M.OpenAIChatCompletion> OpenaiChatCompletionsAsync(M.OpenaiChatCompletionsRequest body, CancellationToken cancellationToken = default)
```

### OpenaiCompletionsAsync(body)

OpenAI-compatible text completions, for editors' autocomplete

Goes on from the prompt with a model on this computer, with no chat template (#1119, contract 1.172). With a suffix, the model writes what belongs between prompt and suffix, when its entry in /v1/models has fill_in_the_middle. Always raw: model is raw:<model id>, and the key needs raw access, as on /v1/chat/completions. OpenAI's other sampling fields apply too.

Parameters:

- `body`: The request.

```csharp
Task<M.OpenAICompletion> OpenaiCompletionsAsync(M.OpenaiCompletionsRequest body, CancellationToken cancellationToken = default)
```

### OpenaiEmbeddingsAsync(body)

OpenAI Embeddings

Embeds input with the installed embedding model, the one knowledge search uses (#1357, contract 1.125), whatever model the request names. input is a string or a list of up to 2048 strings; token arrays are refused. encoding_format is float (the default) or base64 (little-endian float32s). dimensions, when given, must be the model's own. usage counts about four characters a token.

Parameters:

- `body`: The request.

```csharp
Task OpenaiEmbeddingsAsync(M.OpenaiEmbeddingsRequest body, CancellationToken cancellationToken = default)
```

### OpenaiListModelsAsync()

OpenAI-compatible model list

auto, each profile as profile:<id>, each profile whose strategy is swarm as swarm:<id> (#1135, contract 1.88), and each deployed specialized AI as sai:<slug>.

```csharp
Task<M.OpenAIModelList> OpenaiListModelsAsync(CancellationToken cancellationToken = default)
```

### OpenaiResponsesAsync(body)

OpenAI Responses, for coding agents

OpenAI's Responses format, driving a chat model on this computer directly with the request's own tools, as raw:<model> does on /v1/chat/completions (#843, contract 1.73). model is a model id, with or without raw:. instructions, input (a string, or messages with input_text, input_image, and output_text parts, function_call, and function_call_output items; reasoning items are left out), function tools, tool_choice, max_output_tokens, temperature, top_p, and parallel_tool_calls are converted to the model's Chat Completions and back. Toskar keeps no responses, so previous_response_id is refused: send the whole conversation, as with store set to false. With stream, the answer comes as the response.* events, each with a sequence_number. Needs raw access, as raw:<model> does. model swarm:<profile> (#1135, contract 1.88) spreads a request with tools to the least busy of the profile's swarm models and computers, as raw, and runs a full swarm for one without, answering with the coordinator's answer after a reasoning item of its progress.

Parameters:

- `body`: The request.

```csharp
Task OpenaiResponsesAsync(M.OpenaiResponsesRequest body, CancellationToken cancellationToken = default)
```

### OpenaiSpeechAsync(body)

OpenAI audio speech

Reads input (at most 4096 characters) aloud in the voice live voice speaks with (#1357, contract 1.125), a sentence at a time, whatever model the request names. voice is a Kokoro, Piper, or Kitten voice; OpenAI's names, such as alloy, mean the language's own voice. response_format pcm answers raw 24 kHz 16-bit little-endian PCM; every other format, mp3 included, answers WAV, with Content-Type audio/wav.

Parameters:

- `body`: The request.

```csharp
Task<byte[]> OpenaiSpeechAsync(M.OpenaiSpeechRequest body, CancellationToken cancellationToken = default)
```

### OpenaiTranscriptionsAsync(body)

OpenAI audio transcriptions

Turns a recording into text with Whisper on this computer, at the quality voice mode hears with (#1357, contract 1.125), whatever model the request names. Multipart: file (at most 25 MB, any format ffmpeg reads), language (a hint such as en; empty detects it), and response_format, which is json (the default), text, verbose_json (with language, duration, and segments), srt, or vtt.

Parameters:

- `body`: The request.

```csharp
Task OpenaiTranscriptionsAsync(M.OpenaiTranscriptionsRequest body, CancellationToken cancellationToken = default)
```

### OutboundPairingAsync(code)

The offer this computer made for a code

Parameters:

- `code`: The code.

```csharp
Task<M.PairingOffer> OutboundPairingAsync(string code, CancellationToken cancellationToken = default)
```

### PairDeviceAsync(body)

A phone exchanges the code for its own key (no key needed; local network only)

Parameters:

- `body`: The request.

```csharp
Task<M.PairedDevice> PairDeviceAsync(M.PairDeviceRequest body, CancellationToken cancellationToken = default)
```

### PairNodeAsync(body)

Offer to pair with a discovered computer

Parameters:

- `body`: The request.

```csharp
Task<M.PairingSession> PairNodeAsync(M.PairNodeRequest body, CancellationToken cancellationToken = default)
```

### ParseAutomationAsync(body)

Read a request such as "every morning at 8, tell me if the price is below $500" into an automation

Parameters:

- `body`: The request.

```csharp
Task<M.AutomationRequest> ParseAutomationAsync(M.ParseAutomationRequest body, CancellationToken cancellationToken = default)
```

### ParseMCPAsync(body)

Read pasted settings, a web address, or a command line into server specs and what each still needs

Parameters:

- `body`: The request.

```csharp
Task ParseMCPAsync(M.ParseMCPRequest? body = null, CancellationToken cancellationToken = default)
```

### PauseAutomationAsync(id)

Pause an automation

Parameters:

- `id`: The id.

```csharp
Task<M.Automation> PauseAutomationAsync(string id, CancellationToken cancellationToken = default)
```

### PeekInviteAsync(token)

What a one-time sign-in link is for (#206)

Parameters:

- `token`: The token.

```csharp
Task<M.Invite> PeekInviteAsync(string token, CancellationToken cancellationToken = default)
```

### PendingPairingsAsync()

Pairing offers waiting for approval on this computer

```csharp
Task<List<M.PairingOffer>> PendingPairingsAsync(CancellationToken cancellationToken = default)
```

### PeopleActivityAsync(person, limit)

Who changed whom (#592)

Newest first. Adding, changing, disabling, removing, setting passwords, making links, and revoking keys and devices; never a password.

Parameters:

- `person`: Only entries by or about this person.
- `limit`: At most this many, 100 by default and 500 at most.

```csharp
Task<List<M.ActivityEntry>> PeopleActivityAsync(string? person = null, long? limit = null, CancellationToken cancellationToken = default)
```

### PersonCapabilitiesAsync(id)

What one person may use (#589)

Parameters:

- `id`: The id.

```csharp
Task<M.PersonCapabilities> PersonCapabilitiesAsync(string id, CancellationToken cancellationToken = default)
```

### PersonDevicesAsync(id)

A person's connected devices (#592)

Parameters:

- `id`: The id.

```csharp
Task<List<M.APIKey>> PersonDevicesAsync(string id, CancellationToken cancellationToken = default)
```

### PersonKeysAsync(id)

A person's API keys, other than their devices (#592)

Parameters:

- `id`: The id.

```csharp
Task<List<M.APIKey>> PersonKeysAsync(string id, CancellationToken cancellationToken = default)
```

### PersonLinkAsync(id)

A new one-time link for a person; a reset link once they have a sign-in

Parameters:

- `id`: The id.

```csharp
Task<M.InviteLink> PersonLinkAsync(string id, CancellationToken cancellationToken = default)
```

### PickVoicePersonaAsync(body)

Pick the voice persona you're read aloud in (#1319)

Your own choice, whatever your role; an empty id goes back to each language's own voice (contract 1.129).

Parameters:

- `body`: The request.

```csharp
Task<M.VoicePersonas> PickVoicePersonaAsync(M.PickVoicePersonaRequest body, CancellationToken cancellationToken = default)
```

### PortalVisitorLinkAsync(id, vid)

A new link for an invited visitor (#205)

Replaces any link they haven't used.

Parameters:

- `id`: The id.
- `vid`: The vid.

```csharp
Task<M.VisitorLink> PortalVisitorLinkAsync(string id, string vid, CancellationToken cancellationToken = default)
```

### PreviewAutomationAsync(body)

Check an automation and show its next runs without saving it

Parameters:

- `body`: The request.

```csharp
Task<M.AutomationPreview> PreviewAutomationAsync(M.AutomationInput body, CancellationToken cancellationToken = default)
```

### PreviewBenchmarkShareAsync(id)

What sharing a finished benchmark would send, model by model

Sends nothing (contract 1.194, #964). Admins only.

Parameters:

- `id`: The id.

```csharp
Task<List<M.BenchmarkShare>> PreviewBenchmarkShareAsync(string id, CancellationToken cancellationToken = default)
```

### PreviewModelFromURLAsync(body)

What a download from a URL would bring, without downloading it

The file and its size (and its vision projector's) from the repository, the free space where models are kept, whether it's already a model here, and copies of the same file other apps have (by name, Ollama's SHA-256 blob, or a large file's exact size), which can be added where they are instead (#611).

Parameters:

- `body`: The request.

```csharp
Task<M.URLPreview> PreviewModelFromURLAsync(M.InstallFromURLRequest body, CancellationToken cancellationToken = default)
```

### PreviewWebAPIAsync(body)

Read an OpenAPI description and list the operations it would make into tools

Parameters:

- `body`: The request.

```csharp
Task<M.WebAPISpec> PreviewWebAPIAsync(M.PreviewWebAPIRequest body, CancellationToken cancellationToken = default)
```

### PutDataMeaningAsync(id, body)

Save what a word means in a data source, replacing what it meant

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.DataMeaning> PutDataMeaningAsync(string id, M.DataMeaningInput body, CancellationToken cancellationToken = default)
```

### PutLicenseAsync(xToskarShell, body)

Set Toskar Pro's trial or Unlock (the desktop app only)

Only the Toskar Pro desktop app on this computer, with the `X-Toskar-Shell` secret it started Core with (`TOSKAR_SHELL_SECRET`). Anything else gets 403 `SHELL_ONLY`.

Parameters:

- `xToskarShell`: The xToskarShell.
- `body`: The request.

```csharp
Task<M.License> PutLicenseAsync(string xToskarShell, M.PutLicenseRequest body, CancellationToken cancellationToken = default)
```

### PutModelRatingAsync(id, body)

Rate a model 1–5 stars, and share the rating with the community or keep it on this computer

Sharing sends the stars, tags, model identity, hardware class, a random rating ID, and the app version to the ratings service. `share` false withdraws a rating that was shared. A 502 means the rating was saved here but the service could not be reached.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelRating> PutModelRatingAsync(string id, M.PutModelRatingRequest body, CancellationToken cancellationToken = default)
```

### PutRelayTokenAsync()

Hand over a subscription's relay token (#456)

Body {token, enable}. token is the route token the app got for this computer by exchanging a store receipt with Toskar's relay; the computer keeps it and registers and keeps its tunnel there. A paired device may send it, from home or through the remote listener. enable also turns access from anywhere on, and needs an Admin (403 ROLE_REQUIRED). Answers state: the relay client's state, or off. 400 RELAY_TOKEN_INVALID for a token that isn't for this computer's route, has expired, or the relay doesn't take (the computer asks it first; RELAY_UNREACHABLE when it can't), RELAY_TOKEN_SHORTER for one that ends before the token in use while that one still works (#1258), RELAY_TOKEN_NOT_NEEDED when an organization's relay is set.

```csharp
Task PutRelayTokenAsync(CancellationToken cancellationToken = default)
```

### PutSettingsAsync(body)

Update settings (same as PATCH)

Parameters:

- `body`: The request.

```csharp
Task<JsonObject> PutSettingsAsync(JsonObject body, CancellationToken cancellationToken = default)
```

### QualityResultsAsync()

Toskar's public quality results

What Toskar's test runs have measured, per model, computer, and date, from the public dataset, kept for an hour. No ranking or overall score. Scores are comparable within one method_version. Without the dataset, live is false and results is empty (#593, contract 1.80).

```csharp
Task<M.QualityResults> QualityResultsAsync(CancellationToken cancellationToken = default)
```

### ReadAloudAsync(body)

Read text aloud on this computer; the audio is kept as a file in the chat

Parameters:

- `body`: The request.

```csharp
Task<M.SpokenText> ReadAloudAsync(M.ReadAloudRequest body, CancellationToken cancellationToken = default)
```

### ReadListedPluginAsync(body, lang)

Download a plugin of the directory and read it, without running it

The file comes from its maker's GitHub release, and is kept only with the SHA-256 the registry lists. The answer is what POST /api/v1/mcp/bundles gives for a file, and it is added the same way. Admin (#587, contract 1.217).

Parameters:

- `body`: The request.
- `lang`: The language to describe it in, such as pt-BR, when the file has a translation near it (contract 1.222)

```csharp
Task<M.MCPBundle> ReadListedPluginAsync(M.ReadListedPluginRequest body, string? lang = null, CancellationToken cancellationToken = default)
```

### ReadMCPBundleAsync(body, lang)

Read an MCP bundle (.mcpb), without running it

The body is the file, up to 512 MB. The answer says what it is, the settings to ask for, and the id to add it with, POST /api/v1/mcp/servers. It is kept for an hour. Admin (#587, contract 1.210).

Parameters:

- `body`: The request.
- `lang`: The language to describe it in, such as pt-BR, when the file has a translation near it (contract 1.222)

```csharp
Task<M.MCPBundle> ReadMCPBundleAsync(byte[] body, string? lang = null, CancellationToken cancellationToken = default)
```

### ReadPageResourceAsync(id, page, body)

Read a resource of a page's source for it

Parameters:

- `id`: The id.
- `page`: The page.
- `body`: The request.

```csharp
Task<M.MCPResourceResult> ReadPageResourceAsync(string id, string page, M.ReadPageResourceRequest body, CancellationToken cancellationToken = default)
```

### ReceivePairingOfferAsync(body)

Receive a pairing offer from another computer

Parameters:

- `body`: The request.

```csharp
Task<M.PairingSession> ReceivePairingOfferAsync(M.PairingOffer body, CancellationToken cancellationToken = default)
```

### RecommendModelsAsync(purpose)

Recommended models for this computer

Parameters:

- `purpose`: What the model is for, such as chat or coding

```csharp
Task<M.Recommendation> RecommendModelsAsync(string? purpose = null, CancellationToken cancellationToken = default)
```

### RefreshKnowledgeSourceAsync(id)

Reindex a source; a failure is recorded on the source

Parameters:

- `id`: The id.

```csharp
Task<M.KnowledgeSource> RefreshKnowledgeSourceAsync(string id, CancellationToken cancellationToken = default)
```

### RefreshNodesAsync()

Look for computers again

```csharp
Task<M.OK> RefreshNodesAsync(CancellationToken cancellationToken = default)
```

### RegisterPushAsync(body)

Register this device's push handle

A paired phone or tablet gives the sealed handle the push relay made from its push token. Only a paired device's key may; another gets PUSH_DEVICE_ONLY. The computer never sees the token. Disconnecting the device ends its pushes.

Parameters:

- `body`: The request.

```csharp
Task<M.PushStatus> RegisterPushAsync(M.RegisterPushRequest body, CancellationToken cancellationToken = default)
```

### RemoveClonedVoiceAsync(id)

Delete a voice made from a recording (#1319)

Deletes the voice and its recording; a language set to it goes back to automatic. Admins only (contract 1.160).

Parameters:

- `id`: The id.

```csharp
Task<M.VoiceSettings> RemoveClonedVoiceAsync(string id, CancellationToken cancellationToken = default)
```

### RemoveCloningAsync()

Remove voice cloning (#1319)

Deletes its program and model; the voices made are kept and read in their languages' automatic voices until it's installed again. Admins only (contract 1.160).

```csharp
Task<M.VoiceSettings> RemoveCloningAsync(CancellationToken cancellationToken = default)
```

### RemoveDoneSharedListItemsAsync(id)

Remove every checked-off item for good

Parameters:

- `id`: The id.

```csharp
Task RemoveDoneSharedListItemsAsync(string id, CancellationToken cancellationToken = default)
```

### RemoveImageModelAsync(id)

Delete an installed image model to free its space

Parameters:

- `id`: The id.

```csharp
Task<M.ImageSetup> RemoveImageModelAsync(string id, CancellationToken cancellationToken = default)
```

### RemoveImportedChatsAsync(source)

Remove your imported chats (#1359)

Deletes the caller's chats imported from source (chatgpt, claude, openwebui), or all imported chats when source is left out. Chats of their own stay.

Parameters:

- `source`: The source.

```csharp
Task<M.ChatImports> RemoveImportedChatsAsync(string? source = null, CancellationToken cancellationToken = default)
```

### RemoveKittenAsync()

Remove Kitten TTS 2 mini (#1304)

Deletes its program and voices; the languages it read go back to their automatic voices. Admins only (contract 1.112).

```csharp
Task<M.VoiceSettings> RemoveKittenAsync(CancellationToken cancellationToken = default)
```

### RemoveMCPServerAsync(id)

Stop a tool source, remove its tools, and delete its stored secrets

Parameters:

- `id`: The id.

```csharp
Task RemoveMCPServerAsync(string id, CancellationToken cancellationToken = default)
```

### RemovePersonAsync(id, body, transferTo)

Remove a person (#592)

Revokes their keys and devices, signs them out, and deletes their data or gives it to transfer_to. Nobody removes themselves or the Owner, and only the Owner removes Admins. The body's confirm must be their name.

Parameters:

- `id`: The id.
- `body`: The request.
- `transferTo`: A person to give their chats, memories, automations, files, and notifications to, instead of deleting them.

```csharp
Task RemovePersonAsync(string id, M.RemovePersonRequest body, string? transferTo = null, CancellationToken cancellationToken = default)
```

### RemovePortalVisitorAsync(id, vid)

Remove an invited visitor (#205)

They're disabled and signed out at once.

Parameters:

- `id`: The id.
- `vid`: The vid.

```csharp
Task RemovePortalVisitorAsync(string id, string vid, CancellationToken cancellationToken = default)
```

### RemovePrivatePassphraseAsync()

Keep your private items without a passphrase (#453)

```csharp
Task<M.PrivateStatus> RemovePrivatePassphraseAsync(CancellationToken cancellationToken = default)
```

### RemoveProjectFileAsync(id, name)

Remove a file from a project

Parameters:

- `id`: The id.
- `name`: The name.

```csharp
Task RemoveProjectFileAsync(string id, string name, CancellationToken cancellationToken = default)
```

### RemoveReolinkCameraAsync(camera)

Remove a camera beside the connection's (#1476)

Parameters:

- `camera`: The camera.

```csharp
Task<M.ConnectorStatus> RemoveReolinkCameraAsync(string camera, CancellationToken cancellationToken = default)
```

### RemoveSharedListItemAsync(id, item)

Remove an item for good

Parameters:

- `id`: The id.
- `item`: The item.

```csharp
Task RemoveSharedListItemAsync(string id, string item, CancellationToken cancellationToken = default)
```

### RemoveVideoModelAsync(id)

Delete an installed video model to free its space

Parameters:

- `id`: The id.

```csharp
Task<M.ImageSetup> RemoveVideoModelAsync(string id, CancellationToken cancellationToken = default)
```

### ReplaceMCPServerAsync(id, body)

Change how a tool source is reached, then check it. Blank secret values keep the stored ones.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task ReplaceMCPServerAsync(string id, M.ReplaceMCPServerRequest? body = null, CancellationToken cancellationToken = default)
```

### ResetAppAsync(body, deleteModels)

Reset application to defaults

Clears chats, custom profiles, tasks, and API keys; restores settings and built-in profiles. Downloaded models and runtimes are kept unless delete_models is true. The client should clear local UI state and restart onboarding. Not reversible.

Parameters:

- `body`: The request.
- `deleteModels`: The deleteModels.

```csharp
Task<JsonObject> ResetAppAsync(M.ResetAppRequest? body = null, string? deleteModels = null, CancellationToken cancellationToken = default)
```

### ResetProfileAsync(id)

Put a built-in profile back to how Toskar ships it

Parameters:

- `id`: The id.

```csharp
Task<JsonObject> ResetProfileAsync(string id, CancellationToken cancellationToken = default)
```

### RestoreBackupAsync(body)

Restore a backup (Admin)

Unpacks and checks the backup while Toskar runs. It takes the place of this computer's data at the next start, which is right away with restart_now. What it replaces is kept in a pre-restore folder in the data folder.

Parameters:

- `body`: The request.

```csharp
Task<M.RestoreStatus> RestoreBackupAsync(M.RestoreInput body, CancellationToken cancellationToken = default)
```

### RestoreMemoryAsync(body)

Undo every learned change kept after a time

Parameters:

- `body`: The request.

```csharp
Task<M.MemoryRestored> RestoreMemoryAsync(M.RestoreMemoryRequest body, CancellationToken cancellationToken = default)
```

### ResumeAutomationAsync(id)

Resume an automation

Parameters:

- `id`: The id.

```csharp
Task<M.Automation> ResumeAutomationAsync(string id, CancellationToken cancellationToken = default)
```

### RevokeJoinTokenAsync(id)

Revoke an unused join token

Parameters:

- `id`: The id.

```csharp
Task<M.JoinToken> RevokeJoinTokenAsync(string id, CancellationToken cancellationToken = default)
```

### RevokeNodeAsync(id)

Stop trusting a paired computer

Parameters:

- `id`: The id.

```csharp
Task RevokeNodeAsync(string id, CancellationToken cancellationToken = default)
```

### RevokePersonDeviceAsync(id, key)

Disconnect one of a person's devices (#592)

Parameters:

- `id`: The id.
- `key`: The key.

```csharp
Task RevokePersonDeviceAsync(string id, string key, CancellationToken cancellationToken = default)
```

### RevokePersonKeyAsync(id, key)

Revoke one of a person's keys (#592)

Parameters:

- `id`: The id.
- `key`: The key.

```csharp
Task RevokePersonKeyAsync(string id, string key, CancellationToken cancellationToken = default)
```

### RoleCapabilitiesAsync()

What each role may use (#589)

Every capability in order, each role's, and the defaults each role ships with. The Owner always has everything.

```csharp
Task<M.RoleCapabilities> RoleCapabilitiesAsync(CancellationToken cancellationToken = default)
```

### RotateAPIKeyAsync(id)

Replace a key's secret; the old one stops working

Parameters:

- `id`: The id.

```csharp
Task<M.NewAPIKey> RotateAPIKeyAsync(string id, CancellationToken cancellationToken = default)
```

### RotateNotificationSecretAsync(id)

Replace a webhook's signing secret; the old one stops working

Parameters:

- `id`: The id.

```csharp
Task<M.DestinationSecret> RotateNotificationSecretAsync(string id, CancellationToken cancellationToken = default)
```

### RunAutomationAsync(id)

Run an automation now

Parameters:

- `id`: The id.

```csharp
Task<M.AutomationRunInfo> RunAutomationAsync(string id, CancellationToken cancellationToken = default)
```

### RunBackupAsync()

Start a backup now (Admin)

Returns at once with running true; GET /backup shows when it is done. To restore, POST /backup/restore, or toskarctl restore while Toskar is stopped.

```csharp
Task<M.BackupStatus> RunBackupAsync(CancellationToken cancellationToken = default)
```

### RunHookAsync(token, body)

Start the automation a webhook link belongs to

The token in the link is the only proof, so this needs no API key. The request body (up to 64 KB, any type) goes to the run as data from the caller, never as instructions. One automation's link takes a call at most every 10 seconds.

Parameters:

- `token`: The token.
- `body`: The request.

```csharp
Task<M.HookRun> RunHookAsync(string token, string? body = null, CancellationToken cancellationToken = default)
```

### SaveComfyWorkflowAsync(body)

Save a ComfyUI workflow, or replace the one with its name (Admin)

graph is the workflow exported from ComfyUI with Workflow › Export (API). Without inputs, they are detected. The name is made lowercase with dashes. A workflow needs a prompt or an image input.

Parameters:

- `body`: The request.

```csharp
Task<M.ComfyWorkflow> SaveComfyWorkflowAsync(M.SaveComfyWorkflowRequest body, CancellationToken cancellationToken = default)
```

### SearchConversationsAsync(q, limit)

Find your chats by what was said in them

Matches the words in q, in any case, against the messages of the caller's chats, and answers each chat once, with its newest matching message and the text around the match, newest first (#1365, contract 1.146). A q shorter than 2 characters answers an empty list. With an embedding model installed, chats about the same thing in other words follow, marked by_meaning (#1585, contract 1.151).

Parameters:

- `q`: The q.
- `limit`: The limit.

```csharp
Task<List<M.ChatMatch>> SearchConversationsAsync(string? q = null, long? limit = null, CancellationToken cancellationToken = default)
```

### SearchKnowledgeAsync(body)

Search connected knowledge

Parameters:

- `body`: The request.

```csharp
Task<List<M.KnowledgeHit>> SearchKnowledgeAsync(M.SearchKnowledgeRequest body, CancellationToken cancellationToken = default)
```

### SearchPluginDirectoryAsync(q, offset)

Search the plugins of the Official MCP Registry (#587, contract 1.217)

From the list toskar.ai makes of the registry once a day, read when this is asked and the copy kept here is over 12 hours old. Only plugins with a file for this kind of computer, 30 at a time, reviewed and most downloaded first. Admin.

Parameters:

- `q`: Words that must all be in its name, title, or description
- `offset`: The offset.

```csharp
Task<M.PluginDirectory> SearchPluginDirectoryAsync(string? q = null, long? offset = null, CancellationToken cancellationToken = default)
```

### SendChatBrowserInputAsync(id, body)

Click and type on a page taken over

In order, on the page itself. What is typed is neither kept nor logged (contract 1.177).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task SendChatBrowserInputAsync(string id, M.BrowserInputRequest? body = null, CancellationToken cancellationToken = default)
```

### SendClientToolResultAsync(body)

Send the result of one of the app's own tools

Answers a tool_call event from a streamed chat sent with client_tools (contract 1.147,

Parameters:

- `body`: The request.

```csharp
Task<M.ClientToolAnswered> SendClientToolResultAsync(M.ClientToolResult body, CancellationToken cancellationToken = default)
```

### SendReportAsync()

Send a problem report to Toskar (#588)

Body {product (core, the default, or apps), app, where, code, error, note, email, details, last_stop}. Core scrubs the error and note as it scrubs its own report, adds that report when details is true, and sends it to Toskar's report service (https://toskar.ai/api/report, or TOSKAR_REPORT_URL), which files it as an issue in a private repository, grouped with others for the same error and version. A reply address goes to the Toskar team by email, never into the issue. Answers {status: created or added, number}. Each one is listed in What left this computer as problem_report. Members and paired devices may send. 400 REPORT_INVALID; 403 REPORTS_OFF while problem_reports is off (the default); 429 REPORT_RATE_LIMITED; 502 REPORTS_UNAVAILABLE when the service can't be reached or isn't set up, for the client to send by email instead (contract 1.40).

```csharp
Task SendReportAsync(CancellationToken cancellationToken = default)
```

### SetAccessRecordAsync(body)

Turn the access record on or off, and set how long it's kept (contract 1.190)

Parameters:

- `body`: The request.

```csharp
Task SetAccessRecordAsync(M.SetAccessRecordRequest body, CancellationToken cancellationToken = default)
```

### SetAnimalAlertAsync(body)

Turn a camera's animal alert on or off, and set its animals (#1508)

Turning one on also starts downloading a model that can see pictures when none is installed and one fits. Turning it off keeps the automation, paused. Admins only (contract 1.165).

Parameters:

- `body`: The request.

```csharp
Task<M.AnimalAlerts> SetAnimalAlertAsync(M.AnimalAlertSet body, CancellationToken cancellationToken = default)
```

### SetAPIKeyPermissionsAsync(id, body)

Change what an API key may ask of the assistant

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task SetAPIKeyPermissionsAsync(string id, M.SetAPIKeyPermissionsRequest? body = null, CancellationToken cancellationToken = default)
```

### SetBackupAsync(body)

Change the backup folder, schedule, how many to keep, or the passphrase (Admin)

The passphrase is stored in the secrets folder and never returned. An empty passphrase keeps the stored one. A schedule other than off needs a passphrase.

Parameters:

- `body`: The request.

```csharp
Task<M.BackupStatus> SetBackupAsync(M.SetBackupRequest body, CancellationToken cancellationToken = default)
```

### SetComfyUIAsync(body)

Connect a ComfyUI, change its token, or disconnect it (Admin)

The token is stored in the secrets folder, sent as a Bearer token, and never returned. An empty token keeps the stored one; clear_token removes it; an empty base_url disconnects.

Parameters:

- `body`: The request.

```csharp
Task<M.ComfyUIStatus> SetComfyUIAsync(M.SetComfyUIRequest body, CancellationToken cancellationToken = default)
```

### SetDependencyUpdatesAsync(id, body)

Turn automatic updates on or off for one dependency (#1574)

For llama.cpp and reolink-cli, which Toskar updates by itself as it starts and weekly. off keeps the installed version until Update now or automatic again; the dependency_updates setting still turns them all off. Admins only (contract 1.149).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Dependency> SetDependencyUpdatesAsync(string id, M.DependencyPatch body, CancellationToken cancellationToken = default)
```

### SetExternalServerAsync(body)

Set the external server's base URL and API key

The key is stored in the secrets folder and never returned. An empty api_key keeps the stored one; clear_key removes it; an empty base_url turns the server off.

Parameters:

- `body`: The request.

```csharp
Task<M.ExternalServer> SetExternalServerAsync(M.SetExternalServerRequest body, CancellationToken cancellationToken = default)
```

### SetMemoryLearningAsync(body)

Turn learning from conversations on or off for the person

Parameters:

- `body`: The request.

```csharp
Task<M.MemoryLearning> SetMemoryLearningAsync(M.SetMemoryLearningRequest body, CancellationToken cancellationToken = default)
```

### SetModelAlwaysRunningAsync(id, body)

Keep a model running

Keep a chat model installed on this computer loaded, or let the idle sweep unload it again. Turning it on loads it. It loads when Toskar starts and again if it stops, and is not unloaded when idle (#966, contract 1.94). On a graphics card with memory of its own it steps aside while a picture or clip is made, and loads again two minutes after the last one ends (#1566).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelAlwaysRunning> SetModelAlwaysRunningAsync(string id, M.SetModelAlwaysRunningRequest body, CancellationToken cancellationToken = default)
```

### SetModelContextAsync(id, body)

Set a model's context window

The context window a chat model installed on this computer starts with: 0 for Auto (the largest of 8K, 16K, or 32K at which it is still an excellent fit), or one of its context_options. A loaded model starts again with it on its next request (#962, contract 1.69).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelContext> SetModelContextAsync(string id, M.SetModelContextRequest body, CancellationToken cancellationToken = default)
```

### SetModelProjectorAsync(id, body)

Give an added model its vision projector

A GGUF vision projector (mmproj) on this computer, copied beside the model so it can see pictures (#467).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelVision> SetModelProjectorAsync(string id, M.SetModelProjectorRequest body, CancellationToken cancellationToken = default)
```

### SetModelSlotsAsync(id, body)

Set how many requests a model answers at once

How many requests a chat model installed on this computer answers at once, 1 to 4, so a swarm can run that many agents on it together. llama-server starts with --parallel set to it, and each slot keeps the whole context window, so the model takes more memory. A loaded model starts again with it on its next request (#1135, contract 1.88).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelSlots> SetModelSlotsAsync(string id, M.SetModelSlotsRequest body, CancellationToken cancellationToken = default)
```

### SetModelSpeculationAsync(id, body)

Turn guessing ahead Auto or Off for a model

Speculative decoding for a chat model installed on this computer: auto (on where this llama-server has it) or off. A loaded model changes when it next starts (#835, contract 1.67).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ModelSpeculation> SetModelSpeculationAsync(string id, M.SetModelSpeculationRequest body, CancellationToken cancellationToken = default)
```

### SetMyPreferencesAsync(body)

Save your own languages (#206)

The request's person's App language, assistant language, model suggestions, thinking sound, and notices for their finished automations, whatever their role. The Owner's are the install's, which others start from until they choose. Answers with the person's settings.

Parameters:

- `body`: The request.

```csharp
Task<JsonObject> SetMyPreferencesAsync(M.SetMyPreferencesRequest body, CancellationToken cancellationToken = default)
```

### SetNothingLeavesAsync(body)

Turn "Nothing leaves this computer" on or off, and set the addresses still allowed (#232, contract 1.189)

While it's on, Toskar connects to no other computer but the allowed ones: names, IP addresses, and ranges such as 192.168.1.0/24. What was refused fails with NOTHING_LEAVES. GET /api/v1/privacy returns it as nothing_leaves, and GET /api/v1/settings whether it's on.

Parameters:

- `body`: The request.

```csharp
Task SetNothingLeavesAsync(M.SetNothingLeavesRequest body, CancellationToken cancellationToken = default)
```

### SetOwnAvatarAsync(body)

Keep your own voice chat avatar

An SVG of at most 200 KB. Toskar keeps shapes, paths, gradients, clipping and embedded PNG, JPEG or WebP pictures, and leaves out everything else, such as scripts, fonts and links to other sites. It then shows the picture in voice chat. Refused with INVALID_AVATAR when it isn't usable SVG, and with AVATAR_UPLOADS_OFF when an Admin turned uploads off for Members.

Parameters:

- `body`: The request.

```csharp
Task<M.OwnAvatarSaved> SetOwnAvatarAsync(string body, CancellationToken cancellationToken = default)
```

### SetOwnThinkingSoundAsync(body)

Keep your own thinking sound

A 16-bit PCM WAV recording, at most 8 MB. Toskar trims the silence around it, keeps at most 1.5 seconds, fades it in and out, and makes it as soft as the bubbles. A silent or unreadable file is refused with INVALID_SOUND.

Parameters:

- `body`: The request.

```csharp
Task SetOwnThinkingSoundAsync(byte[] body, CancellationToken cancellationToken = default)
```

### SetPersonalizationAsync(body)

Save how the person likes answers. Style only; it cannot grant a permission.

Parameters:

- `body`: The request.

```csharp
Task SetPersonalizationAsync(M.PersonalStyle? body = null, CancellationToken cancellationToken = default)
```

### SetPersonCapabilitiesAsync(id, body)

Allow or Block something for one person (#589)

true allows, false blocks, and null is as their role's. The Owner's are fixed.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.PersonCapabilities> SetPersonCapabilitiesAsync(string id, Dictionary<string, bool?> body, CancellationToken cancellationToken = default)
```

### SetPersonProfilesAsync(id, body)

Pin a Member or Visitor to profiles (#345)

profiles: a list replaces their role's pin, [] is any profile, and null is their role's again. The Owner and Admins can't be pinned.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Person> SetPersonProfilesAsync(string id, M.SetPersonProfilesRequest body, CancellationToken cancellationToken = default)
```

### SetPluginRulesAsync(body)

Turn plugins off, or allow only listed ones (#587, contract 1.215)

Installed plugins the rules don't allow stop at once and stay installed. Admin.

Parameters:

- `body`: The request.

```csharp
Task<M.PluginRules> SetPluginRulesAsync(M.SetPluginRulesRequest body, CancellationToken cancellationToken = default)
```

### SetPrivatePassphraseAsync(body)

Lock your private items with a passphrase, or change it (#453)

Parameters:

- `body`: The request.

```csharp
Task<M.PrivateRecovery> SetPrivatePassphraseAsync(M.SetPrivatePassphraseRequest body, CancellationToken cancellationToken = default)
```

### SetQuietHoursAsync(body)

Set quiet hours

Parameters:

- `body`: The request.

```csharp
Task<M.QuietHours> SetQuietHoursAsync(M.QuietHours body, CancellationToken cancellationToken = default)
```

### SetRoleCapabilitiesAsync(role, body)

Change what a role may use (#589)

Only the Owner changes the Admins'. The Owner's are fixed.

Parameters:

- `role`: The role.
- `body`: The request.

```csharp
Task<Dictionary<string, bool>> SetRoleCapabilitiesAsync(string role, Dictionary<string, bool> body, CancellationToken cancellationToken = default)
```

### SetRoleProfilesAsync(role, body)

Pin a role to profiles (#345)

Parameters:

- `role`: The role.
- `body`: The request.

```csharp
Task<M.ProfilePins> SetRoleProfilesAsync(string role, M.SetRoleProfilesRequest body, CancellationToken cancellationToken = default)
```

### SetRunRetentionAsync(body)

Set how long run records are kept; 0 keeps them

Parameters:

- `body`: The request.

```csharp
Task SetRunRetentionAsync(M.SetRunRetentionRequest? body = null, CancellationToken cancellationToken = default)
```

### SetSpeechVoiceAsync(language, body)

Choose the voice a language is read aloud in (#1304)

Used by live voice mode, POST /api/v1/speech/say, and the doorbell. An empty voice goes back to automatic: Kokoro where it speaks the language, then Kitten when it's installed, then Piper. Admins only (contract 1.112).

Parameters:

- `language`: A language code, such as de
- `body`: The request.

```csharp
Task<M.VoiceSettings> SetSpeechVoiceAsync(string language, M.SetSpeechVoiceRequest body, CancellationToken cancellationToken = default)
```

### SetTestPromptsAsync(id, body)

Set the prompts evaluation compares

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task<List<M.EvalPrompt>> SetTestPromptsAsync(string id, M.SetTestPromptsRequest body, CancellationToken cancellationToken = default)
```

### SetToolAccessAsync(body)

Set who gets one source's tools (Admin)

who is everyone (removes the rule), admins, or chosen (Admins and the people and profiles listed).

Parameters:

- `body`: The request.

```csharp
Task<M.ToolAccessList> SetToolAccessAsync(M.ToolAccessInput body, CancellationToken cancellationToken = default)
```

### SetToolEnabledAsync(id, body)

Turn a tool on or off

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ToolEnabled> SetToolEnabledAsync(string id, M.SetToolEnabledRequest body, CancellationToken cancellationToken = default)
```

### SetUpFeatureAsync(id)

Set up everything a feature still needs (#1355)

Starts installing every missing need that this computer, or a paired one, can install: models, the voice, and picture or clip models. It returns at once; GET /api/v1/features shows how it's going. Admins only (contract 1.119).

Parameters:

- `id`: The id.

```csharp
Task<M.Feature> SetUpFeatureAsync(string id, CancellationToken cancellationToken = default)
```

### ShareBenchmarkAsync(id, body)

Share a finished benchmark's speeds with the community

Sends exactly what the preview says and a random rating ID to the ratings service, and answers as the preview does. Sharing the same model and setup again replaces what was shared. The share_benchmarks setting does this for every benchmark that finishes. Admins only (contract 1.194, #964).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<List<M.BenchmarkShare>> ShareBenchmarkAsync(string id, M.ShareBenchmarkRequest? body = null, CancellationToken cancellationToken = default)
```

### ShareChatAsync(id, body)

Share a chat as a read-only page on the network, or get the link it has (#1585)

Members and Visitors need the share_chats capability, off until an Admin allows it.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.ChatShare> ShareChatAsync(string id, M.ShareChatRequest? body = null, CancellationToken cancellationToken = default)
```

### ShareProjectAsync(id, body)

Share a project

Replaces who the project is shared with, for `view` or `chat`. Everyone in it reads all its chats. The chats of someone left out move out of it and stay theirs.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Project> ShareProjectAsync(string id, M.ShareProjectRequest body, CancellationToken cancellationToken = default)
```

### ShowMessageVersionAsync(id, mid)

Show a version of its point in the chat, with what followed it (#447)

Parameters:

- `id`: The id.
- `mid`: The mid.

```csharp
Task<List<M.Message>> ShowMessageVersionAsync(string id, string mid, CancellationToken cancellationToken = default)
```

### SignInAsync(body)

Sign in with a username and password (#206)

Sets the session cookie. Five failures for a username in 15 minutes, or twenty from an address in ten, answer 429 SIGN_IN_THROTTLED for a while.

Parameters:

- `body`: The request.

```csharp
Task<M.Principal> SignInAsync(M.SignInRequest body, CancellationToken cancellationToken = default)
```

### SignInMCPServerAsync(id, body)

Start signing in to the tool source's service; returns the address to open

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task SignInMCPServerAsync(string id, M.SignInMCPServerRequest? body = null, CancellationToken cancellationToken = default)
```

### SignOutAsync()

Sign out this browser

```csharp
Task SignOutAsync(CancellationToken cancellationToken = default)
```

### SignOutMCPServerAsync(id)

Forget the tool source's sign-in

Parameters:

- `id`: The id.

```csharp
Task SignOutMCPServerAsync(string id, CancellationToken cancellationToken = default)
```

### SpeechSayAsync(body)

Read a little text aloud in the computer's voice (#795)

Answers a WAV file (16-bit PCM, mono, 24 kHz) of the text, read in live voice mode's voice: Kokoro where it speaks the language (English, Spanish, French, Italian, Portuguese), Piper elsewhere. Nothing is kept. Meant for a client that speaks an answer as it arrives, a sentence or a few at a time (at most 1000 characters). voice is a Kokoro voice such as af_heart or a Piper voice; empty is the language's own. language is the text's, such as en or pt-BR; empty detects it. Visitors and paired devices may use it, with the voice capability (contract 1.101).

Parameters:

- `body`: The request.

```csharp
Task<byte[]> SpeechSayAsync(M.SpeechSayRequest body, CancellationToken cancellationToken = default)
```

### SpeechVoicesAsync()

The Voice settings (#1304)

Kitten TTS 2 mini's install, and each language read-aloud speaks with the voices it can be read in and the one chosen. Admins only (contract 1.112).

```csharp
Task<M.VoiceSettings> SpeechVoicesAsync(CancellationToken cancellationToken = default)
```

### StartBenchmarkAsync(body)

Start a multi-model benchmark

Parameters:

- `body`: The request.

```csharp
Task<M.BenchmarkJob> StartBenchmarkAsync(M.BenchmarkRequest body, CancellationToken cancellationToken = default)
```

### StartDevicePairingAsync(body)

Show a 6-digit code a phone connects with, replacing any other

Parameters:

- `body`: The request.

```csharp
Task<M.DevicePairing> StartDevicePairingAsync(M.StartDevicePairingRequest? body = null, CancellationToken cancellationToken = default)
```

### StartImageSetupAsync(body)

Install stable-diffusion.cpp and an image model in the background

Parameters:

- `body`: The request.

```csharp
Task<M.ImageSetup> StartImageSetupAsync(M.StartImageSetupRequest body, CancellationToken cancellationToken = default)
```

### StartImportSuggestionsAsync()

Look through the person's imported chats with the main model for things to remember; nothing is saved (#1578)

```csharp
Task<M.MemorySuggestions> StartImportSuggestionsAsync(CancellationToken cancellationToken = default)
```

### StartModelAsync(id, body)

Load a model

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.RunningModelView> StartModelAsync(string id, M.StartModelRequest? body = null, CancellationToken cancellationToken = default)
```

### StartMoveAsync(body)

Move a paired computer's Toskar here (Admin)

Asks the paired computer, where an Admin has to allow it. This one then copies its models and data, and starts again as that computer's Toskar. What was here goes to a pre-restore folder. The other one sets its data aside and starts fresh. GET /move shows how far it is. While its data is handed over, the other one refuses every change with 503 MOVING (contract 1.176,

Parameters:

- `body`: The request.

```csharp
Task<M.MoveStatus> StartMoveAsync(M.MoveInput body, CancellationToken cancellationToken = default)
```

### StartOIDCAsync(return)

Go to the provider to sign in (#206)

Redirects to the provider with PKCE, and sets a short-lived cookie with the sign-in's state. return is the path in Toskar to go to afterwards.

Parameters:

- `return`: The return.

```csharp
Task StartOIDCAsync(string? @return = null, CancellationToken cancellationToken = default)
```

### StartPrivateOverAsync()

Delete all your private items and their key, for a lost passphrase (#453)

```csharp
Task<M.PrivateStatus> StartPrivateOverAsync(CancellationToken cancellationToken = default)
```

### StartSubscriptionCheckoutAsync()

Subscribe to access from anywhere here, with Stripe (#639)

Body {plan}: monthly or yearly. Opens a Stripe checkout at yeix.io, which bills for Toskar, for this computer's route on Toskar's relay, and answers {url}, its page, for the person to open. Toskar then asks the relay every few seconds whether it's paid; once it is, it keeps the relay token, turns access from anywhere on, and renews the token as the subscription does. Admins only. 400 SUBSCRIPTION_PLAN_INVALID; 409 SUBSCRIPTION_IN_APP_ONLY in the Mac App Store's copy, SUBSCRIPTION_OWN_RELAY with an organization's relay, SUBSCRIPTION_ACTIVE when this computer already has a current token; 503 RELAY_SOLD_OUT when Toskar's relay takes no new subscriptions; 502 BILLING_UNAVAILABLE.

```csharp
Task StartSubscriptionCheckoutAsync(CancellationToken cancellationToken = default)
```

### StartSwarmAsync(body)

Start a swarm

Runs prompt as a swarm turn in conversation_id, or a new chat, in the background (contract 1.88, #1135). Returns the swarm at once; its agents fill in when the coordinator has planned them, and swarm.* events on /events follow it. A chat with no project gets one named after the job. Questions only for now: a task in a folder runs as one. Needs the member role.

Parameters:

- `body`: The request.

```csharp
Task<M.Swarm> StartSwarmAsync(M.StartSwarmRequest body, CancellationToken cancellationToken = default)
```

### StartTrainingAsync(id, body)

Start training

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task<M.TrainingJob> StartTrainingAsync(string id, M.StartTrainingRequest? body = null, CancellationToken cancellationToken = default)
```

### StartVideoSetupAsync(body)

Install stable-diffusion.cpp and a video model in the background

Parameters:

- `body`: The request.

```csharp
Task<M.ImageSetup> StartVideoSetupAsync(M.StartVideoSetupRequest body, CancellationToken cancellationToken = default)
```

### StartWebAPISignInAsync(id)

Start signing in to a web API that uses OAuth's authorization code grant (#1593); Admin

Parameters:

- `id`: The id.

```csharp
Task<M.WebAPISignIn> StartWebAPISignInAsync(string id, CancellationToken cancellationToken = default)
```

### StopChatAsync(body)

Stop a conversation's running turn

Parameters:

- `body`: The request.

```csharp
Task<M.ChatStopped> StopChatAsync(M.StopChatRequest body, CancellationToken cancellationToken = default)
```

### StopModelAsync(id, body)

Unload a model instance

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.OK> StopModelAsync(string id, M.StopModelRequest? body = null, CancellationToken cancellationToken = default)
```

### StopMoveAsync()

Stop a move to this computer, or take back the permission for one from it (Admin)

```csharp
Task<M.MoveStatus> StopMoveAsync(CancellationToken cancellationToken = default)
```

### StopSharingChatAsync(id)

Switch a chat's share link off

Parameters:

- `id`: The id.

```csharp
Task StopSharingChatAsync(string id, CancellationToken cancellationToken = default)
```

### StopSwarmAsync(id)

Stop a swarm

Stops every agent and the coordinator's turn. What they wrote stays in their chats. To stop one agent, stop its chat with POST /api/v1/chat/stop; the others go on.

Parameters:

- `id`: The id.

```csharp
Task<M.ChatStopped> StopSwarmAsync(string id, CancellationToken cancellationToken = default)
```

### TakeBackMoveAsync()

Use this computer again after its Toskar moved (Admin)

Puts the data that was set aside back and starts again with it. The computer it moved to keeps its copy.

```csharp
Task<M.MoveStatus> TakeBackMoveAsync(CancellationToken cancellationToken = default)
```

### TakeOverChatBrowserAsync(id)

Take over the page

Toskar finishes the step it is on, then waits until the page is handed back (contract 1.177).

Parameters:

- `id`: The id.

```csharp
Task<M.BrowserView> TakeOverChatBrowserAsync(string id, CancellationToken cancellationToken = default)
```

### TestNotificationDestinationAsync(id)

Send a test notification now

Parameters:

- `id`: The id.

```csharp
Task<M.OK> TestNotificationDestinationAsync(string id, CancellationToken cancellationToken = default)
```

### TestToolAsync(id, body)

Run a tool once with the given arguments

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<JsonObject> TestToolAsync(string id, M.TestToolRequest body, CancellationToken cancellationToken = default)
```

### ToolActivityAsync()

Recent tool calls and pending approvals

```csharp
Task<List<M.ToolActivity>> ToolActivityAsync(CancellationToken cancellationToken = default)
```

### ToolProvidersAsync()

Each computer's providers for tools that can run on any paired computer, and their state

```csharp
Task<List<M.NodeToolProviders>> ToolProvidersAsync(CancellationToken cancellationToken = default)
```

### TrainingBackendsAsync()

Trainers on this computer and whether each can run

```csharp
Task<List<M.TrainingBackend>> TrainingBackendsAsync(CancellationToken cancellationToken = default)
```

### TrainingBaseModelsAsync(goal)

Trainable base models, ranked for a goal

Parameters:

- `goal`: The goal.

```csharp
Task<List<M.TrainingBaseModel>> TrainingBaseModelsAsync(string? goal = null, CancellationToken cancellationToken = default)
```

### TrainingPlanAsync(id)

Training plan: fit, downloads, disk, time, and the computer to train on

Parameters:

- `id`: Specialized AI id

```csharp
Task<M.TrainingPlan> TrainingPlanAsync(string id, CancellationToken cancellationToken = default)
```

### TrainingSamplesAsync()

Sample material files

```csharp
Task<List<M.TrainingSample>> TrainingSamplesAsync(CancellationToken cancellationToken = default)
```

### TranscribeRecordingAsync(body)

A recording's text, for speaking a message instead of typing it (yeixio/toskar-apps#155)

The recording is attached first with POST /api/v1/artifacts (audio). Runs speech.transcribe (Whisper) on this computer or a paired one that has it, and answers the text for the person to check before sending. Visitors and paired devices may use it.

Parameters:

- `body`: The request.

```csharp
Task<M.Transcription> TranscribeRecordingAsync(M.TranscribeRecordingRequest body, CancellationToken cancellationToken = default)
```

### TryTopicsAsync(id, body)

Try one message against a profile's topic controls (#345)

message (up to 2000 characters), and optional topics: draft topic controls used in place of the saved ones. Nothing is saved. The answer is a quick one, without tools, knowledge, or memories.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task TryTopicsAsync(string id, M.TryTopicsRequest body, CancellationToken cancellationToken = default)
```

### UndeployAIAsync(id)

Stop serving a specialized AI

Parameters:

- `id`: Specialized AI id

```csharp
Task<M.SpecializedAI> UndeployAIAsync(string id, CancellationToken cancellationToken = default)
```

### UndoMemoryChangeAsync(id)

Undo one learned change

Parameters:

- `id`: The id.

```csharp
Task UndoMemoryChangeAsync(string id, CancellationToken cancellationToken = default)
```

### UnlockPrivateAsync(body)

Unlock your private items with the passphrase or the recovery code (#453)

Parameters:

- `body`: The request.

```csharp
Task<M.PrivateStatus> UnlockPrivateAsync(M.UnlockPrivateRequest body, CancellationToken cancellationToken = default)
```

### UnregisterPushAsync()

Stop pushes to this device

```csharp
Task UnregisterPushAsync(CancellationToken cancellationToken = default)
```

### UpdateAddedModelAsync(id, body)

Rename or retag an added model

For a model added from a file or a link; catalog models keep their own (#467). Tags are general, coding, reasoning, and writing; vision comes with a projector.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.AddedModel> UpdateAddedModelAsync(string id, M.UpdateAddedModelRequest body, CancellationToken cancellationToken = default)
```

### UpdateAIAsync(id, body)

Update a specialized AI

Parameters:

- `id`: Specialized AI id
- `body`: The request.

```csharp
Task<M.SpecializedAI> UpdateAIAsync(string id, M.UpdateAIRequest body, CancellationToken cancellationToken = default)
```

### UpdateAutomationAsync(id, body)

Change only the fields given

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Automation> UpdateAutomationAsync(string id, M.AutomationInput body, CancellationToken cancellationToken = default)
```

### UpdateConversationAsync(id, body)

Update conversation

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Conversation> UpdateConversationAsync(string id, M.UpdateConversationRequest? body = null, CancellationToken cancellationToken = default)
```

### UpdateDependencyAsync(id)

Update one dependency now (#1564)

Starts installing a newer release of llama.cpp, or the reolink-cli this Toskar was built with, and returns at once with the dependency in state updating; GET /api/v1/dependencies shows how it went. Admins only (contract 1.144).

Parameters:

- `id`: The id.

```csharp
Task<M.Dependency> UpdateDependencyAsync(string id, CancellationToken cancellationToken = default)
```

### UpdateExampleAsync(id, eid, body)

Edit or exclude an example

Parameters:

- `id`: Specialized AI id
- `eid`: The eid.
- `body`: The request.

```csharp
Task UpdateExampleAsync(string id, string eid, M.UpdateExampleRequest body, CancellationToken cancellationToken = default)
```

### UpdateKnowledgeSourceAsync(id, body)

Rename a source, replace a text source's content, or change its connection

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.KnowledgeSource> UpdateKnowledgeSourceAsync(string id, M.UpdateKnowledgeSourceRequest body, CancellationToken cancellationToken = default)
```

### UpdateMCPServerAsync(id, body)

Change enabled, allow_sampling, always_offer, share_paired, keywords, or per-tool policies (allow, ask, default)

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task UpdateMCPServerAsync(string id, JsonObject? body = null, CancellationToken cancellationToken = default)
```

### UpdateMemoryAsync(id, body)

Edit, turn off, or keep a memory on this computer only

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Memory> UpdateMemoryAsync(string id, M.UpdateMemoryRequest body, CancellationToken cancellationToken = default)
```

### UpdateNodeAsync(id, body)

Change how a paired computer is used

Sets whether Toskar wakes the computer over the network when it sleeps and only it has the model a chat needs (#1362, contract 1.164).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<JsonObject> UpdateNodeAsync(string id, M.UpdateNodeRequest body, CancellationToken cancellationToken = default)
```

### UpdateNotificationDestinationAsync(id, body)

Change a destination; an empty password keeps the stored one

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.NotificationDestination> UpdateNotificationDestinationAsync(string id, M.NotificationDestinationInput body, CancellationToken cancellationToken = default)
```

### UpdatePortalAsync(id, body)

Change a chat portal (#205)

Any of slug, name, profile_id, tools (none, read_only, profile), memory, language, access (open, passcode), passcode (empty removes it), branding (a JSON object), and enabled. Turning it off stops its visitors at once.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Portal> UpdatePortalAsync(string id, JsonObject body, CancellationToken cancellationToken = default)
```

### UpdatePrivateItemAsync(id, body)

Replace a private item's contents (#453)

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.PrivateItem> UpdatePrivateItemAsync(string id, M.PrivateItemInput body, CancellationToken cancellationToken = default)
```

### UpdateProfileAsync(id, body)

Update a profile, including its orchestration controls

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<JsonObject> UpdateProfileAsync(string id, JsonObject body, CancellationToken cancellationToken = default)
```

### UpdateProjectAsync(id, body)

Change a project

Fields left out stay as they are. folder needs the admin role and must be a folder on the Toskar computer.

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.Project> UpdateProjectAsync(string id, M.ProjectInput body, CancellationToken cancellationToken = default)
```

### UpdateReolinkCameraAsync(camera, body)

Change a camera beside the connection's; a blank password keeps the stored one (#1476)

Parameters:

- `camera`: The camera.
- `body`: The request.

```csharp
Task<M.ConnectorStatus> UpdateReolinkCameraAsync(string camera, M.UpdateReolinkCameraRequest body, CancellationToken cancellationToken = default)
```

### UpdateSettingsAsync(body)

Update settings

Parameters:

- `body`: The request.

```csharp
Task<JsonObject> UpdateSettingsAsync(JsonObject body, CancellationToken cancellationToken = default)
```

### UpdateSharedListItemAsync(id, item, body)

Reword an item, check it off, or put it back

Parameters:

- `id`: The id.
- `item`: The item.
- `body`: The request.

```csharp
Task<M.SharedListItem> UpdateSharedListItemAsync(string id, string item, M.UpdateSharedListItemRequest body, CancellationToken cancellationToken = default)
```

### UpdateVoicePersonaAsync(id, body)

Change a voice persona (#1319)

Admins only (contract 1.129).

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.VoicePersonas> UpdateVoicePersonaAsync(string id, M.VoicePersona body, CancellationToken cancellationToken = default)
```

### UpdateWebAPIAsync(id, body)

Change an added web API (name, address, key, which operations only read)

Parameters:

- `id`: The id.
- `body`: The request.

```csharp
Task<M.WebAPI> UpdateWebAPIAsync(string id, M.WebAPIPatch body, CancellationToken cancellationToken = default)
```

### UploadArtifactAsync(body)

Upload a file to attach to a chat (up to 25 MB)

Parameters:

- `body`: The request.

```csharp
Task<M.Artifact> UploadArtifactAsync(M.UploadArtifactRequest body, CancellationToken cancellationToken = default)
```

### UploadBackupAsync(body)

Send a backup file to restore (Admin)

The body is the .toskarbackup file itself. Returns the path to give POST /backup/restore; the copy is removed once it's restored.

Parameters:

- `body`: The request.

```csharp
Task<M.UploadedBackup> UploadBackupAsync(byte[] body, CancellationToken cancellationToken = default)
```

### UseComfyWorkflowAsync(name, body)

Use a ComfyUI workflow for new pictures or clips (Admin)

The workflow then makes image.generate's pictures or video.generate's clips in place of the built-in engine, unless a profile chooses otherwise. Another workflow with that use loses it. Empty runs it only by name. The workflow must take a prompt.

Parameters:

- `name`: The name.
- `body`: The request.

```csharp
Task<M.ComfyWorkflow> UseComfyWorkflowAsync(string name, M.UseComfyWorkflowRequest body, CancellationToken cancellationToken = default)
```

### UseImageBuildAsync(body)

Switch stable-diffusion.cpp to its CPU build, or back to its GPU build

Images and video share the program, so this switches both. The GPU build is Metal on macOS and Vulkan on Linux and Windows, used when a GPU with a Vulkan driver is found; a Vulkan build that can't start on the GPU falls back to the CPU build by itself.

Parameters:

- `body`: The request.

```csharp
Task<M.ImageSetup> UseImageBuildAsync(M.UseImageBuildRequest body, CancellationToken cancellationToken = default)
```

### UseVideoBuildAsync(body)

Switch stable-diffusion.cpp to its CPU build, or back to its GPU build

Images and video share the program, so this switches both. The GPU build is Metal on macOS and Vulkan on Linux and Windows, used when a GPU with a Vulkan driver is found; a Vulkan build that can't start on the GPU falls back to the CPU build by itself.

Parameters:

- `body`: The request.

```csharp
Task<M.ImageSetup> UseVideoBuildAsync(M.UseVideoBuildRequest body, CancellationToken cancellationToken = default)
```

### VoicePersonasAsync()

The voice personas, and the one you picked (#1319)

Voices an Admin made from this computer's voices, each with a name, a language and a speed. A persona reads its own language in its voice and every language at its speed, in voice mode, POST /api/v1/speech/say, and at the door for an automation of yours. reads is false when its voice can't read here now, such as a Kitten voice after Kitten was removed; reads_with is then the voice that reads instead (contract 1.129).

```csharp
Task<M.VoicePersonas> VoicePersonasAsync(CancellationToken cancellationToken = default)
```

### VoiceRealtimeAsync(mouthShapes)

Live voice mode, over a WebSocket (#795)

Upgrades to a WebSocket that speaks a subset of OpenAI's Realtime protocol, one JSON event per text message (docs/voice.md; subprotocol realtime). Audio is pcm16, mono, 24 kHz, base64 in input_audio_buffer.append and response.audio.delta. The server finds the end of each turn (server_vad), transcribes it with Whisper, answers it in a chat of the caller's, and speaks the answer with Piper a sentence at a time; talking over an answer stops it. response.done's metadata.toskar_latency has stt_ms, llm_first_token_ms, first_audio_ms, and end_to_end_ms. With mouth_shapes=1 in the query, or mouth_shapes true in session.update, each response.audio.delta has mouth, the shapes a voice avatar's mouth takes through its audio (contract 1.198). Visitors and paired devices may use it, with the voice capability (contract 1.100). 426 WEBSOCKET_REQUIRED without an upgrade; 503 SPEECH_UNAVAILABLE when speech isn't set up.

Parameters:

- `mouthShapes`: 1 adds mouth to each response.audio.delta: [{at_ms, shape}], where shape is closed, open, wide, round or teeth (contract 1.198)

```csharp
Task VoiceRealtimeAsync(string? mouthShapes = null, CancellationToken cancellationToken = default)
```

### WakeNodeAsync(id)

Wake a sleeping paired computer

Sends a Wake-on-LAN packet for up to 90 seconds, until the computer answers; listNodes says when it's online. Admins may wake any computer, others one with wake_when_needed (#1362, contract 1.164).

Parameters:

- `id`: The id.

```csharp
Task WakeNodeAsync(string id, CancellationToken cancellationToken = default)
```

### WarmModelAsync(body)

Start loading the model a chat would use

Starts loading, in the background, the model a chat on the profile would use, and answers at once (#498), so it loads while someone types or speaks. Never loads beside a model that is answering, nor one that wouldn't fit beside those already loaded.

Parameters:

- `body`: The request.

```csharp
Task<M.ModelWarmResponse> WarmModelAsync(M.WarmModelRequest? body = null, CancellationToken cancellationToken = default)
```

### WebAPISignInCallbackAsync(state, code, error)

Where the provider sends the Admin's browser back after signing in to a web API (#1593); Admin. Redirects to Tools.

Parameters:

- `state`: The state.
- `code`: The code.
- `error`: The error.

```csharp
Task WebAPISignInCallbackAsync(string? state = null, string? code = null, string? error = null, CancellationToken cancellationToken = default)
```

### WithdrawSharedBenchmarksAsync(model)

Take back every shared benchmark of a model

The ratings service deletes them (contract 1.194). Admins only.

Parameters:

- `model`: The model.

```csharp
Task WithdrawSharedBenchmarksAsync(string model, CancellationToken cancellationToken = default)
```
