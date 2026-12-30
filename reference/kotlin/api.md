# Every route on `toskar.api`

*Generated from `api/Api.kt`, which `kotlin/scripts/generate.py` writes from Toskar Core's API spec.*

One method for each operation, named after its operationId. Each waits for its answer, so call it off the main thread; an error answer throws a `ToskarException`. The models are in `ai.toskar.api`, and every field is described at [toskar.ai/developers/api](https://toskar.ai/developers/api).

### acceptInvite(token, body)

Use a one-time link to set a username and password, or a new password, and sign in

```kotlin
fun acceptInvite(token: String, body: AcceptInviteRequest): Principal
```

### acceptMemoryChange(id)

Accept a suggested change to a memory you saved

Learning never changes a memory the person saved on its own; it suggests the change (#1589, contract 1.152). Accepting makes it, and it can then be undone like a learned change.

```kotlin
fun acceptMemoryChange(id: String): MemoryChange
```

### addClonedVoice(body)

Make a voice from a recording (#1319)

audio is a 16-bit PCM WAV of one person speaking, 3 to 60 seconds, as base64; the first 20 seconds are kept, in mono at 24 kHz. The voice is then a choice for every language cloning speaks. Admins only (contract 1.160).

```kotlin
fun addClonedVoice(body: AddClonedVoiceRequest): VoiceSettings
```

### addCompanionDevice(body)

Connect a companion device, such as a watch with its phone

A connected device asks for a key of its own for a device that goes along with it (yeixio/toskar-apps#213), for the same person, so it shows in Devices and can be disconnected on its own. It works from anywhere, as no code is typed. The answer is the same as POST /devices/pair's. A person may have 20 connected devices.

```kotlin
fun addCompanionDevice(body: AddCompanionDeviceRequest): PairedDevice
```

### addConversations(id, body)

Add chats as training material

Parameters:

- `id`: Specialized AI id

```kotlin
fun addConversations(id: String, body: AddConversationsRequest): TrainingMaterial
```

### addExample(id, body)

Add an example

Parameters:

- `id`: Specialized AI id

```kotlin
fun addExample(id: String, body: AddExampleRequest): Unit
```

### addMaterial(id, body)

Add material

Parameters:

- `id`: Specialized AI id

```kotlin
fun addMaterial(id: String, body: AddMaterialRequest): TrainingMaterial
```

### addMCPServer(body)

Check a tool source connects and list its tools, then store it and add the tools

Send a gallery entry ({"preset", "values"}), a spec ({"spec", "values"}), or a server from another app ({"import": {"app", "name"}}), or a bundle file's id ({"bundle", "values"}, contract 1.210). redirect_base is the address the browser uses, for a sign-in. When the service needs a sign-in, the source is stored and sign_in_url is returned.

```kotlin
fun addMCPServer(body: AddMCPServerRequest? = null): Unit
```

### addMemory(body)

Add a memory; an existing equal memory is returned instead

```kotlin
fun addMemory(body: AddMemoryRequest): Memory
```

### addPerson(body)

Add a person and make their invite link (Admins add Members and Visitors; the Owner adds Admins too)

```kotlin
fun addPerson(body: AddPersonRequest): AddedPerson
```

### addProjectFile(id, body)

Add a file to a project

The file joins the project's knowledge, which its chats search. A file with the same name is replaced. One that can't be read is refused.

```kotlin
fun addProjectFile(id: String, body: AddProjectFileRequest): Project
```

### addReolinkCamera(body)

Connect a Reolink camera with an address of its own beside the connection's (#1476)

Takes the same values as the connection. Its devices have its ID after the @, such as person@c1, or person@c1.4 for channel 4 when it's a hub. Admins only (contract 1.166).

```kotlin
fun addReolinkCamera(body: AddReolinkCameraRequest): ConnectorStatus
```

### addSharedListItem(id, body)

Add to a shared list

What is already on the list is returned instead, and what was checked off is put back.

```kotlin
fun addSharedListItem(id: String, body: AddSharedListItemRequest): SharedListItem
```

### addWebAPI(body)

Add a web API as tools: an OpenAPI description, or a single request; Admin

```kotlin
fun addWebAPI(body: WebAPIInput): WebAPI
```

### answerMove(body)

Allow or refuse the paired computer that asked to take over (Admin)

Allowing gives that computer everything here, including every person's chats and the saved keys.

```kotlin
fun answerMove(body: MoveAnswer): MoveStatus
```

### anthropicCountTokens()

About how many tokens a Messages request's input takes

The same body as /v1/messages; answers {"input_tokens"} from an estimate (#843, contract 1.72).

```kotlin
fun anthropicCountTokens(): Unit
```

### anthropicMessages(body)

Anthropic-compatible messages, for coding agents

Anthropic's Messages format, driving a chat model on this computer directly with the request's own tools, as raw:<model> does on /v1/chat/completions (#843, contract 1.72). model is a model id, with or without raw:. Text, image, tool_use, and tool_result blocks, tools with input_schema, tool_choice (auto, any, tool, none), stop_sequences, and sampling are converted to the model's Chat Completions and back. With stream, the answer comes as Anthropic's events (message_start, content_block_start, content_block_delta with text_delta or input_json_delta, content_block_stop, message_delta, message_stop). The key may also come as x-api-key, and needs raw access, as raw:<model> does. Errors use Anthropic's shape, {"type":"error","error":{"type","message"}}. model swarm:<profile> (#1135, contract 1.88) spreads a request with tools to the least busy of the profile's swarm models and computers, as raw, and runs a full swarm for one without, answering with the coordinator's answer after a thinking block of its progress.

```kotlin
fun anthropicMessages(body: AnthropicMessagesRequest): Unit
```

### approvePairing(id, body)

Approve a pairing offer

```kotlin
fun approvePairing(id: String, body: ApprovePairingRequest? = null): PairingSession
```

### browseModels(q, limit)

Search Hugging Face for GGUF models

```kotlin
fun browseModels(q: String? = null, limit: Long? = null): List<BrowseModel>
```

### callPageTool(id, page, body)

Run a tool for a page

Only a tool of the page's own source, which the source lets its pages use (#587, contract 1.216). It has the permission it has in the chat, so this may wait for tool.requested to be answered; its events carry page, page_source and tool_name. Answers as the source did, an MCP tool result.

```kotlin
fun callPageTool(id: String, page: String, body: CallPageToolRequest): MCPToolResult
```

### cancelBenchmark(id)

Cancel a running benchmark

```kotlin
fun cancelBenchmark(id: String): OK
```

### cancelDevicePairing()

Stop showing the code

```kotlin
fun cancelDevicePairing(): Unit
```

### cancelImageSetup()

Stop the setup in progress; what was downloaded is kept and resumed next time

```kotlin
fun cancelImageSetup(): ImageSetup
```

### cancelRestore()

Cancel the backup waiting to be restored (Admin)

```kotlin
fun cancelRestore(): RestoreStatus
```

### cancelSubscriptionCheckout()

Close the checkout opened here before it's paid (#1257)

Forgets the open Stripe checkout, so Toskar stops asking the relay about it and Settings offers the plans again. Admins only. 404 CHECKOUT_NONE when no checkout is open.

```kotlin
fun cancelSubscriptionCheckout(): Unit
```

### cancelTrainingJob(id)

Cancel a training job

```kotlin
fun cancelTrainingJob(id: String): TrainingJob
```

### cancelVideoSetup()

Stop the setup in progress; what was downloaded is kept and resumed next time

```kotlin
fun cancelVideoSetup(): ImageSetup
```

### changeMyPassword(body)

Change your own password (#592)

With your current one. A password an Admin set with must_change is changed here before anything else works; until then other routes answer PASSWORD_CHANGE_REQUIRED. You're signed out everywhere else.

```kotlin
fun changeMyPassword(body: ChangeMyPasswordRequest): Principal
```

### changePerson(id, body)

Rename, change the role of, disable, or enable a person

The Owner's role is fixed and they can't be disabled; nobody changes their own role or disables themselves. Disabling signs the person out everywhere and stops their keys.

```kotlin
fun changePerson(id: String, body: ChangePersonRequest): Person
```

### chat(body, xToskarProject)

Send a chat message

Without stream, returns {content, metrics}. With stream, a server-sent event stream of token events, then done; an error event ends it early.

Parameters:

- `xToskarProject`: The folder a client on this computer is working in, path-escaped: where a turn's commands run and what its file tools reach. Ignored from another computer.

```kotlin
fun chat(body: ChatRequest, xToskarProject: String? = null): ChatAnswer
```

### checkConnector(id)

Check the stored credential again

```kotlin
fun checkConnector(id: String): Unit
```

### checkMCPServer(id)

Connect again and list the tools

```kotlin
fun checkMCPServer(id: String): Unit
```

### checkRemoteAccess()

Check access from anywhere from outside, now (#546)

The relay reaches this computer from the internet, through its tunnel and each direct way in, as a paired device away from home does: TLS to this computer's certificate and GET /api/v1/health. It also runs on its own every 30 minutes and after the relay connects or the ways in change. Answers what GET /api/v1/remote-access does, with check updated. Admins only. 409 REMOTE_ACCESS_OFF when access from anywhere is off or its listener isn't up.

```kotlin
fun checkRemoteAccess(): Unit
```

### claimPairing(body)

Pair using the code shown on the other computer

```kotlin
fun claimPairing(body: ClaimPairingRequest): PairingSession
```

### classifyMaterial(body)

Recommend whether material is for training, knowledge, or both

```kotlin
fun classifyMaterial(body: ClassifyMaterialRequest): ClassifiedMaterial
```

### clearAutomationRuns(id, files)

Clear an automation's history

Removes the automation's finished runs (#1335, contract 1.118). Runs that may still be working stay. With files=true, the camera pictures its runs took go too. Chats a run was continued in stay. The automation's owner, or an Admin, may clear it.

Parameters:

- `files`: Also delete the camera pictures the automation's runs took

```kotlin
fun clearAutomationRuns(id: String, files: Boolean? = null): ClearedRuns
```

### clearCache(name)

Clear one cache

```kotlin
fun clearCache(name: String): Unit
```

### closeChatBrowser(id)

Stop the turn and close the chat's browser

Forgets the page and its sign-ins (contract 1.177).

```kotlin
fun closeChatBrowser(id: String): Unit
```

### compactConversation(id)

Compact a chat now (#342)

Summarizes its older messages whatever its size, keeping the newest verbatim. NOTHING_TO_COMPACT for a chat too short.

```kotlin
fun compactConversation(id: String): ConversationSummary
```

### connectService(id, body)

Check values with the service, then store them and add its tools

```kotlin
fun connectService(id: String, body: ConnectServiceRequest? = null): Unit
```

### continueAutomationRun(id, runId)

Open a run's result in a chat to reply to

Returns the chat the result was already posted to, or makes one with the result as its first answer, marked with meta.automation_run.

```kotlin
fun continueAutomationRun(id: String, runId: String): ContinuedRun
```

### conversationFromSummary(id)

A new chat that begins with this chat's summary (#342)

```kotlin
fun conversationFromSummary(id: String): Conversation
```

### createAI(body)

Create a specialized AI

```kotlin
fun createAI(body: CreateAIRequest): SpecializedAI
```

### createAPIKey(body)

Create an API key; the secret is shown only in this response

```kotlin
fun createAPIKey(body: CreateAPIKeyRequest): NewAPIKey
```

### createAutomation(body)

Create an automation

```kotlin
fun createAutomation(body: AutomationInput): Automation
```

### createConversation(body)

Create conversation

```kotlin
fun createConversation(body: CreateConversationRequest? = null): Conversation
```

### createDiagnostics(body)

Create a diagnostics bundle

```kotlin
fun createDiagnostics(body: CreateDiagnosticsRequest? = null): DiagnosticsBundle
```

### createDraftedAutomation(id, draftId)

Create the automation an answer drafted, as it was drafted

For the card under an answer with meta.automation (contract 1.185). The request can't change the draft, so a phone's key may make it. Creating it again returns the automation it already made.

Parameters:

- `draftId`: The draft's id, from the answer's meta.automation

```kotlin
fun createDraftedAutomation(id: String, draftId: String): Automation
```

### createExampleAI()

Create the example specialized AI

```kotlin
fun createExampleAI(): SpecializedAI
```

### createJoinToken(body)

Make a one-time join token and the command that adds a computer to this network

The token is shown once and only its proof key is kept. It lasts `ttl_minutes` (15 by default, at most 1440) and can be used once. Refused with 409 when other computers can't reach this one's Bifrost.

```kotlin
fun createJoinToken(body: CreateJoinTokenRequest? = null): JoinTokenCreated
```

### createKnowledgeSource(body)

Connect a file, folder, upload, pasted text, database, or web API

```kotlin
fun createKnowledgeSource(body: CreateKnowledgeSourceRequest): KnowledgeSource
```

### createNotificationDestination(body)

Add an email or webhook destination; a webhook's signing secret is returned this once

```kotlin
fun createNotificationDestination(body: NotificationDestinationInput): CreatedDestination
```

### createPortal(body)

Add a chat portal (#205)

slug (2 to 40 lowercase letters, digits, or dashes) and name are required. It starts with no tools, no memory, passcode access (passcode required), and on.

```kotlin
fun createPortal(body: JsonObject): Portal
```

### createPrivateItem(body)

Keep a private note, checklist, or table (#453)

```kotlin
fun createPrivateItem(body: PrivateItemInput): PrivateItem
```

### createProfile(body)

Create a profile

```kotlin
fun createProfile(body: JsonObject): JsonObject
```

### createProject(body)

Make a project

```kotlin
fun createProject(body: ProjectInput): Project
```

### createSharedList(body)

Make a shared list

```kotlin
fun createSharedList(body: CreateSharedListRequest): SharedList
```

### createTask(body)

Run a prompt as a task

```kotlin
fun createTask(body: CreateTaskRequest): Task
```

### createVoicePersona(body)

Make a voice persona (#1319)

voice is one of language's voices from GET /api/v1/speech/voices; speed is 0.5 to 2, and 0 or omitted is 1. Admins only (contract 1.129).

```kotlin
fun createVoicePersona(body: VoicePersona): VoicePersonas
```

### decideTool(body)

Answer a tool approval request

```kotlin
fun decideTool(body: DecideToolRequest): Status
```

### deleteAI(id)

Delete a specialized AI

Parameters:

- `id`: Specialized AI id

```kotlin
fun deleteAI(id: String): Unit
```

### deleteAPIKey(id)

Delete an API key

```kotlin
fun deleteAPIKey(id: String): Unit
```

### deleteArtifact(id)

Delete a file

```kotlin
fun deleteArtifact(id: String): Unit
```

### deleteAutomation(id)

Delete an automation

```kotlin
fun deleteAutomation(id: String): Unit
```

### deleteAutomationRun(id, runId)

Delete one finished run

A run that may still be working answers 409 AUTOMATION_RUN_IN_PROGRESS (#1335, contract 1.118).

```kotlin
fun deleteAutomationRun(id: String, runId: String): Unit
```

### deleteComfyWorkflow(name)

Remove a saved ComfyUI workflow (Admin)

```kotlin
fun deleteComfyWorkflow(name: String): Unit
```

### deleteConversation(id)

Delete conversation

```kotlin
fun deleteConversation(id: String): Unit
```

### deleteConversations(body)

Delete several conversations

Deletes the caller's chats among ids, with their messages and files, in one request (#452, contract 1.25). Another person's chat, or one that doesn't exist, is skipped as not_found.

```kotlin
fun deleteConversations(body: DeleteConversationsRequest): ConversationsDeleted
```

### deleteDataMeaning(id, mid)

Forget a saved meaning

```kotlin
fun deleteDataMeaning(id: String, mid: String): Unit
```

### deleteExample(id, eid)

Delete an example

Parameters:

- `id`: Specialized AI id

```kotlin
fun deleteExample(id: String, eid: String): Unit
```

### deleteExport(id, rev)

Delete an exported file

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun deleteExport(id: String, rev: String): Unit
```

### deleteKnowledgeSource(id)

Remove a source and its index

```kotlin
fun deleteKnowledgeSource(id: String): Unit
```

### deleteMaterial(id, mid)

Remove material

Parameters:

- `id`: Specialized AI id

```kotlin
fun deleteMaterial(id: String, mid: String): Unit
```

### deleteMemory(id)

Delete a memory

```kotlin
fun deleteMemory(id: String): Unit
```

### deleteModel(id, body, nodeId)

Delete a model file

```kotlin
fun deleteModel(id: String, body: DeleteModelRequest? = null, nodeId: String? = null): Unit
```

### deleteModelRating(id)

Remove this person's rating, withdrawing it first if it was shared

```kotlin
fun deleteModelRating(id: String): Unit
```

### deleteMovedModels()

Delete the models left on the computer Toskar moved from (Admin)

Deletes the model files the new computer copied, when they are still here as they were and no model installed here now uses them. Nothing else in the models folder is touched (contract 1.176,

```kotlin
fun deleteMovedModels(): MoveStatus
```

### deleteNotificationDestination(id)

Remove a destination, its stored secret, and its waiting deliveries

```kotlin
fun deleteNotificationDestination(id: String): Unit
```

### deletePortal(id)

Remove a chat portal (#205)

Its guests can no longer chat.

```kotlin
fun deletePortal(id: String): Unit
```

### deletePrivateItem(id)

Delete a private item (#453)

```kotlin
fun deletePrivateItem(id: String): Unit
```

### deletePrivateItems(body)

Delete several private items (#453)

```kotlin
fun deletePrivateItems(body: DeletePrivateItemsRequest): PrivateDeleted
```

### deleteProfile(id)

Delete a custom profile

```kotlin
fun deleteProfile(id: String): Unit
```

### deleteProject(id, chats)

Delete a project

Deletes the project with its files and its memories. Its chats move out of it, keeping their own folder, unless chats is delete.

Parameters:

- `chats`: delete deletes the project's chats too, with their files.

```kotlin
fun deleteProject(id: String, chats: String? = null): Unit
```

### deleteRunRecords()

Delete run records now

```kotlin
fun deleteRunRecords(): Unit
```

### deleteSharedList(id)

Delete a shared list and what is on it

For the person who made it, and Admins.

```kotlin
fun deleteSharedList(id: String): Unit
```

### deleteSwarm(id)

Delete a swarm

Deletes the record, and the branches a task swarm kept in its folder. Its chats stay, as ordinary chats in its project. A running swarm is refused with SWARM_RUNNING; stop it first.

```kotlin
fun deleteSwarm(id: String): Unit
```

### deleteVoicePersona(id)

Delete a voice persona (#1319)

Whoever picked it goes back to each language's own voice. Admins only (contract 1.129).

```kotlin
fun deleteVoicePersona(id: String): VoicePersonas
```

### deleteWebAPI(id)

Remove a web API, its key, and its tools

```kotlin
fun deleteWebAPI(id: String): Unit
```

### deployedAIs()

Deployed specialized AIs, as model ids sai:<slug>

```kotlin
fun deployedAIs(): List<Model>
```

### deployRevision(id, rev)

Deploy an evaluated revision

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun deployRevision(id: String, rev: String): SpecializedAI
```

### describeTool(id)

One tool's descriptor

```kotlin
fun describeTool(id: String): ToolDescriptor
```

### detectComfyWorkflow(body)

Find a workflow's prompt, negative prompt, seed, picture, and size inputs (Admin)

```kotlin
fun detectComfyWorkflow(body: DetectComfyWorkflowRequest): ComfyWorkflowInputs
```

### disconnectMyDevice(id)

Disconnect one of your devices (#206)

```kotlin
fun disconnectMyDevice(id: String): Unit
```

### disconnectService(id)

Delete the stored credential and remove the service's tools

```kotlin
fun disconnectService(id: String): Unit
```

### disconnectThisDevice()

Disconnect this device, with its companions (#766)

A device's own key disconnects it, as the apps do when the person removes this computer. Its key and its companions' keys, such as its watch's, are revoked, and their notifications stop.

```kotlin
fun disconnectThisDevice(): Unit
```

### dismissLastStop()

Dismiss the last unexpected stop

Forgets it, once it was reported or put away. Admins only (contract 1.171).

```kotlin
fun dismissLastStop(): Unit
```

### dismissMemoryChange(id)

Turn a suggested change down

```kotlin
fun dismissMemoryChange(id: String): Unit
```

### dismissModelRating(id)

Stop asking for a rating of a model

```kotlin
fun dismissModelRating(id: String): Unit
```

### dismissNotification(id)

Hide a notification from the notification center

```kotlin
fun dismissNotification(id: String): Unit
```

### downloadExport(id, rev)

Download the exported GGUF

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun downloadExport(id: String, rev: String): ByteArray
```

### editConversationSummary(id, body)

Correct a chat's summary (#342)

Later summaries keep the correction.

```kotlin
fun editConversationSummary(id: String, body: EditConversationSummaryRequest): ConversationSummary
```

### enterPortal(slug)

Enter a portal as its guest (#205)

With passcode when the portal has one. Makes this browser the portal's guest, signed in by a toskar_portal_<slug> cookie that counts only on requests carrying X-Toskar-Portal. A guest reaches only the portal's chat, with the portal's profile, tools, memory, and language.

```kotlin
fun enterPortal(slug: String): EnteredPortal
```

### evaluateRevision(id, rev)

Compare a revision with the base model

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun evaluateRevision(id: String, rev: String): Evaluation
```

### exportDiagnostics(includeConversations)

Create a diagnostics bundle (a zip without secrets or private keys)

```kotlin
fun exportDiagnostics(includeConversations: String? = null): DiagnosticsBundle
```

### exportRevision(id, rev)

Export a revision as one GGUF file

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun exportRevision(id: String, rev: String): ExportStatus
```

### exportStatus(id, rev)

Export status of a revision

Parameters:

- `id`: Specialized AI id
- `rev`: Revision number

```kotlin
fun exportStatus(id: String, rev: String): ExportStatus
```

### findModelsInOtherApps()

Models other local AI apps keep on this computer

GGUF models LM Studio, Ollama (through its manifests), llama.cpp, and GPT4All already downloaded, to add with POST /api/v1/models/import without downloading them again. Only headers and Ollama's manifests are read; incomplete files and vision projectors are left out (#467). GGUF files put in Toskar's own models folder by hand that aren't models yet come first, as app toskar; one is always added in place (#763). Models in Apple's MLX format are listed too, from the same folders and Hugging Face's cache, with why one can't run here as unsupported (#72, contract 1.169).

```kotlin
fun findModelsInOtherApps(): FoundModels
```

### finishMCPSignIn(body)

Finish a sign-in with the address the browser ended on, from a browser on another computer (contract 1.168)

```kotlin
fun finishMCPSignIn(body: FinishMCPSignInRequest? = null): Unit
```

### forgetLearnedService(service)

Forget what was learned about one service

```kotlin
fun forgetLearnedService(service: String): Unit
```

### forgetLearnedServices()

Forget what was learned about every service

```kotlin
fun forgetLearnedServices(): Unit
```

### forgetOwnAvatar()

Go back to the default character

```kotlin
fun forgetOwnAvatar(): Unit
```

### forgetOwnThinkingSound()

Go back to the bubbles

```kotlin
fun forgetOwnThinkingSound(): Unit
```

### getAbout()

AGPL corresponding-source offer

```kotlin
fun getAbout(): SourceOffer
```

### getAccessRecord(action, personId, before, limit, format)

Who signed in, opened, changed, or deleted what, newest first (#232, contract 1.190)

For Admins. on and keep_days are the record's settings, entries is a page of it, and next is the before that lists the entries after these. An entry has names and IDs, never what a chat or file says. Reading the record is an entry too.

Parameters:

- `limit`: Up to 500; 50 when it's left out
- `format`: csv answers with the whole record as a file

```kotlin
fun getAccessRecord(action: String? = null, personId: String? = null, before: Long? = null, limit: Long? = null, format: String? = null): AccessRecordPage
```

### getAI(id)

A specialized AI with its materials, revisions, and jobs

Parameters:

- `id`: Specialized AI id

```kotlin
fun getAI(id: String): SpecializedAI
```

### getApiTLS()

How the API speaks HTTPS on the local network (#213)

```kotlin
fun getApiTLS(): TLSInfo
```

### getArtifact(id)

One file

```kotlin
fun getArtifact(id: String): Artifact
```

### getArtifactContent(id, inline)

A file's content

Parameters:

- `inline`: 1 shows a PDF or image in the browser instead of downloading it

```kotlin
fun getArtifactContent(id: String, inline: String? = null): ByteArray
```

### getAutomation(id)

An automation with its run history

```kotlin
fun getAutomation(id: String): AutomationDetail
```

### getBackup()

Backup settings, the last result, and the backups in the folder (Admin)

```kotlin
fun getBackup(): BackupStatus
```

### getBenchmark(id)

Get benchmark job status and results

```kotlin
fun getBenchmark(id: String): BenchmarkJob
```

### getCameraPicture(device)

What a Reolink camera sees now (#1476)

Admins only (contract 1.166). The picture isn't kept.

```kotlin
fun getCameraPicture(device: String? = null): ByteArray
```

### getCapabilities(ask)

Capability inventory: what Toskar can do right now

Parameters:

- `ask`: A question such as "Can you generate an image?"; returns the abilities that answer it

```kotlin
fun getCapabilities(ask: String? = null): JsonElement?
```

### getChatBrowser(id, after)

What the chat's browser shows, live

For watching Toskar in its browser (contract 1.177, #1370). With after, the version last seen, it waits up to 20 seconds for something newer, so ask again and again to follow it. A picture comes only when it's newer than after.

```kotlin
fun getChatBrowser(id: String, after: Long? = null): BrowserView
```

### getChatImports()

How many of your chats were imported (#1359)

```kotlin
fun getChatImports(): ChatImports
```

### getChatShare(id)

A chat's read-only page on the network, empty when it isn't shared (contract 1.153)

```kotlin
fun getChatShare(id: String): ChatShare
```

### getChatTurn(id)

What the chat's running turn has done so far

```kotlin
fun getChatTurn(id: String): ChatTurn
```

### getComfyUI()

The connected ComfyUI and what a check finds on it (Admin)

The check reads ComfyUI's /system_stats and /object_info. When it fails, error says why and info is left out.

```kotlin
fun getComfyUI(): ComfyUIStatus
```

### getCommunityRatings()

Everyone's ratings of the models here, from hardware like this computer's and overall

Empty unless `community_ratings` is on. The public summary is downloaded at most once a day; when that fails, the last one is used and `error` says why.

```kotlin
fun getCommunityRatings(): CommunityRatings
```

### getConversationSummary(id)

A chat's auto-compact summary (#342)

What the model sees in place of the chat's older messages, through which message. Every message stays saved.

```kotlin
fun getConversationSummary(id: String): ConversationSummary
```

### getDashboard(range)

What Toskar did over a range of days (#344)

Counts and speeds from the daily counts, never what was asked: requests by where they came from, how many stayed on the person's own computers, and the models, apps and automations behind them. Admins only (contract 1.187).

Parameters:

- `range`: How many days, today included; 30d when absent

```kotlin
fun getDashboard(range: String? = null): Dashboard
```

### getDependencies()

The programs Toskar installs for features, and how each is kept up to date (#1564)

llama.cpp, stable-diffusion.cpp, Kitten TTS, and reolink-cli, each with its installed version, how it updates (automatic, with_toskar, or bundled), its state, and when Toskar last checked and updated it while running. automatic_updates is the `dependency_updates` setting; forced_off says TOSKAR_RUNTIME_UPDATES=off turns updates off. Admins only (contract 1.144).

```kotlin
fun getDependencies(): Dependencies
```

### getDevicePairing()

Whether a phone has connected with the code shown

```kotlin
fun getDevicePairing(): DevicePairing
```

### getDeviceToken()

This computer's device token for Toskar's relay, from anywhere (yeixio/toskar-apps#451)

Answers {token}: the device token GET /remote-access/route also gives, so a paired device away from home gets the newer one after the computer renews, without coming home (contract 1.99). A paired device's key may ask through the remote listener too; the route secret stays home-only. The device token only looks the route's record up and can't open the computer's tunnel. Empty with an organization's relay, or before the relay has made one.

```kotlin
fun getDeviceToken(): DeviceToken
```

### getExternalServer()

The OpenAI-compatible server whose models can be chosen for a chat, and the models it offers

```kotlin
fun getExternalServer(): ExternalServer
```

### getFirstAnswers(days)

How long answers took to start, by app, cold or warm

Chat runs that reached a first token, grouped by the app that asked (the chat request's client) and by whether a model had to load first. Automations are left out.

Parameters:

- `days`: How many days back to look; 7 by default, 90 at most.

```kotlin
fun getFirstAnswers(days: Long? = null): FirstAnswers
```

### getGPUSetup()

What this computer still needs for Toskar to use its GPU

The graphics card found and each missing piece, most basic first, with a fix written for this computer: the Vulkan loader or drivers, permission to open the card's render device, NVIDIA's driver, a Windows card's driver, or the CPU-only llama.cpp build. No problems when the GPU is ready, when there is no GPU, and on macOS.

```kotlin
fun getGPUSetup(): GPUSetup
```

### getHardware()

Local hardware inventory

```kotlin
fun getHardware(): JsonObject
```

### getHealth()

Health check

```kotlin
fun getHealth(): HealthResponse
```

### getImageSetup()

What image generation has installed, the models on offer, and any setup in progress

```kotlin
fun getImageSetup(): ImageSetup
```

### getImportSuggestions()

The person's latest look through their imported chats for things to remember (#1578)

```kotlin
fun getImportSuggestions(): MemorySuggestions
```

### getKnowledgeContent(id)

The text of a pasted or uploaded source

```kotlin
fun getKnowledgeContent(id: String): SourceText
```

### getKnowledgeSource(id)

One source

```kotlin
fun getKnowledgeSource(id: String): KnowledgeSource
```

### getLastStop()

Whether Toskar stopped unexpectedly before this start (#1661)

stop has what the log said last, scrubbed as a report is: after a crash with its trace, or after something else ended Toskar, such as the system running out of memory. It's left out after a stop that was asked for, and when the computer itself restarted. On Windows only a crash is noticed. It stays until it's dismissed. Admins only (contract 1.171).

```kotlin
fun getLastStop(): LastStop
```

### getLicense()

Toskar Pro's trial or Unlock, as its desktop app last said

Core on its own has no license (`kind` empty) and nothing is limited. The Toskar Pro desktop app from the Mac App Store or the Microsoft Store sets a 14-day trial, unlocked, or ended (yeixio/toskar-apps#336). While `limited`, installing models, creating automations, and adding people answer 403 `UNLOCK_REQUIRED`; what's set up keeps working.

```kotlin
fun getLicense(): License
```

### getLog(name, tailBytes)

Read a log file tail

```kotlin
fun getLog(name: String, tailBytes: Long? = null): LogContent
```

### getMCPPrompt(id, name, body)

Fill a prompt; returns its text

```kotlin
fun getMCPPrompt(id: String, name: String, body: GetMCPPromptRequest? = null): Unit
```

### getMCPServer(id)

One tool source

```kotlin
fun getMCPServer(id: String): Unit
```

### getMe()

Who the request is from (#206)

The person, their role, and how Toskar knows. A request from this computer is the Owner's; one with an API key is its person's.

```kotlin
fun getMe(): Me
```

### getMemoryLearning()

Learn from conversations: the person's switch and what was learned (#1371)

```kotlin
fun getMemoryLearning(): MemoryLearning
```

### getModelPlacement(id)

Which computers can run an installed model

```kotlin
fun getModelPlacement(id: String): ModelPlacement
```

### getModelRating(id)

This person's rating of a model, and exactly what sharing it would send

```kotlin
fun getModelRating(id: String): ModelRating
```

### getMove()

This computer's part in moving Toskar to a new computer (Admin)

```kotlin
fun getMove(): MoveStatus
```

### getNetwork()

This computer's network, its Bifrost address and fingerprint, and the computers it trusts

```kotlin
fun getNetwork(): NetworkStatus
```

### getNews(language)

The AI news from toskar.ai

New open models, runtime releases, and AI labs' announcements, a few lines each, from https://toskar.ai/news.json (#750). Read when asked, at most every six hours, and kept in the data folder so it shows offline; each read is listed in What left this computer as `news`. With the `ai_news` setting off, nothing is read and `enabled` is false. Members and Admins.

Parameters:

- `language`: The App language to show the news in, such as fr (contract 1.196). The main model on this computer translates the newest 30 items in the background; ask again while `translation` is working. A language the app doesn't have is English.

```kotlin
fun getNews(language: String? = null): News
```

### getNextApiTLS()

The certificate that replaces one naming the computer (#1263)

Certificates made before #1263 carry the computer's name, which the remote listener and the relay show anyone. Toskar replaces such a certificate once every phone used in the last 30 days has asked for this one (or after 30 days). A phone saves the fingerprint and accepts the switch instead of warning that the computer changed. The fingerprint is empty when no switch is coming.

```kotlin
fun getNextApiTLS(): NextTLSInfo
```

### getNotification(id)

One notification with each channel's delivery

```kotlin
fun getNotification(id: String): Notification
```

### getNotificationDestination(id)

One destination

```kotlin
fun getNotificationDestination(id: String): NotificationDestination
```

### getOIDC()

Whether sign-in with an OpenID Connect provider is offered (#206)

```kotlin
fun getOIDC(): OIDCInfo
```

### getOwnAvatar()

Your own voice chat avatar

The picture voice chat shows when voice_avatar is "own" (#1477, contract 1.138), as cleaned SVG. Parts with the ids body, eye-left, eye-right and mouth move; mouth-open, when there is one, shows while the mouth is open.

```kotlin
fun getOwnAvatar(): ByteArray
```

### getOwnThinkingSound()

Your own thinking sound

The sound voice chat, the phone, the car and the door play in place of the bubbles while an answer is on its way (#1484, contract 1.137), as a 24 kHz mono WAV.

```kotlin
fun getOwnThinkingSound(): ByteArray
```

### getPageFrame(token)

What a page's frame loads

The address in a ToolPage's frame, good for ten minutes (#587, contract 1.216). Needs no key, since a frame can't send one: the address is the proof. The page is its source's code. Its Content-Security-Policy gives it an origin of its own and lets it reach only the websites its source names, never Toskar.

```kotlin
fun getPageFrame(token: String): ByteArray
```

### getPerson(id)

One person (#592)

```kotlin
fun getPerson(id: String): Person
```

### getPersonalization()

How the person likes answers

```kotlin
fun getPersonalization(): PersonalStyle
```

### getPluginRules()

Which plugins may run on this computer (#587, contract 1.215)

```kotlin
fun getPluginRules(): PluginRules
```

### getPortal(id)

One chat portal (#205)

```kotlin
fun getPortal(id: String): Portal
```

### getPortalPage(slug)

What a portal's page shows (#205)

Its name, access, language, and branding, and whether this browser is already its guest. Answers without signing in.

```kotlin
fun getPortalPage(slug: String): PortalPage
```

### getPortalUsage(id)

How much a portal is used (#205)

Visitors who wrote, conversations, and messages they sent, over the last 7 and 30 days.

```kotlin
fun getPortalUsage(id: String): PortalUsage
```

### getPrivacy()

Run record retention and a 30-day summary of what left this computer

```kotlin
fun getPrivacy(): Unit
```

### getPrivateItem(id)

One private item (#453)

```kotlin
fun getPrivateItem(id: String): PrivateItem
```

### getPrivateStatus()

Whether your private items are locked (#453)

Private items are encrypted, and only their own person reads them, whatever anyone's role. Members and up, from a browser or a phone; a key made in API Access is refused with KEY_NOT_PRIVATE (contract 1.188).

```kotlin
fun getPrivateStatus(): PrivateStatus
```

### getProfile(id)

One profile

```kotlin
fun getProfile(id: String): JsonObject
```

### getProfilePins()

The profiles each pinnable role is kept to (#345)

```kotlin
fun getProfilePins(): ProfilePins
```

### getProject(id)

One project

```kotlin
fun getProject(id: String): Project
```

### getProjectChat(id, chat)

Read a chat in a project

Its title and what was said, without files or steps. Only its own person can go on with it.

```kotlin
fun getProjectChat(id: String, chat: String): ProjectChatView
```

### getPromptCache(days)

How much of chats' later turns each model read from its prompt cache

Per model, the prompt and cached tokens of chat turns after a chat's first, where the model ran on this computer and was already running (#838). Automations are left out.

Parameters:

- `days`: How many days back to look; 7 by default, 90 at most.

```kotlin
fun getPromptCache(days: Long? = null): PromptCache
```

### getPushStatus()

Push to the Toskar app on this device (#460)

What a paired phone or tablet needs to register with the push relay (the relay and this computer's key, which the relay seals into the device's handle), and whether this device has registered. See docs/push.md.

```kotlin
fun getPushStatus(): PushStatus
```

### getQuietHours()

Quiet hours

```kotlin
fun getQuietHours(): QuietHours
```

### getRemoteAccess()

Access from anywhere's setting and its listener (#456)

enabled, port, address (a forwarded address, when set), listening (the address it listens on) or error, port_mapping, mapped and mapped_by (pcp, nat-pmp, or upnp) for the router port it opened, map_error, ipv6, reachable (direct, ipv6, manual, relay, or none) with reason (off, not_listening, carrier_nat, or no_port), relay (name, state: no_token, ended (contract 1.41: the token ran out with nothing to renew it, so it isn't sent; a new one takes over within a minute), connecting, connected, or error, and error, its code) while the relay client runs, and check, the last outside check (#546, contract 1.28): at, relay and direct (each way in with address, ok, reason, and ms), tried, and error when the last attempt didn't reach the relay (CHECK_UNSUPPORTED, CHECK_TOO_SOON, NO_TOKEN, RELAY_UNREACHABLE). With Toskar's relay, subscription (#639, contract 1.38): state (none, pending, active, or ended; contract 1.41: ended also when the token from the app's store or a subscription ran out, with expires the day it did), store (stripe when bought here in Settings, app when bought in the Toskar app), expires, open (whether Toskar's relay takes new subscriptions now, when known), checkout (the open checkout's page while pending), error (the last exchange's code when it didn't reach the relay), and in_app_only (contract 1.39: this copy is the Mac App Store's, which neither sells nor manages it; the Toskar app on a phone or tablet does), relay, the relay it's for when that isn't Toskar's own, such as a developer's (#1266), and prices, what the checkout charges for monthly and yearly (amount in the currency's major unit, and currency), from billing once it has answered (#1257). Set it with PATCH /api/v1/settings: remote_access_enabled, remote_access_port, remote_access_address, remote_access_port_mapping, remote_access_relay (an organization's relay, empty for Toskar's), and remote_access_relay_secret (its enrollment secret; write-only, empty clears it).

```kotlin
fun getRemoteAccess(): Unit
```

### getReport(lastStop)

What a problem report sends, scrubbed

Versions and the kind of computer, and for an Admin Core's last 40 warnings and errors. Email addresses, keys, tokens, home folder names, the computer's name, and internet addresses are taken out first. Members and paired devices may call it.

Parameters:

- `lastStop`: true for the log from before Toskar last stopped unexpectedly, with a crash's trace, in place of the latest warnings and errors (#1661, contract 1.171). Admins only.

```kotlin
fun getReport(lastStop: Boolean? = null): DiagnosticsReport
```

### getRestoreStatus()

The backup waiting to be restored at Toskar's next start (Admin)

```kotlin
fun getRestoreStatus(): RestoreStatus
```

### getRouteSecret()

The route secret, for a paired device on the home network (#456)

route_secret (base64url, 32 bytes), route_id, relay (the relay this computer uses away from home), and token, the computer's current token for Toskar's relay when it has one (contract 1.27), so each paired device can look it up away from home. Given only on the home network, never through the remote listener; pairing (POST /api/v1/devices/pair) returns them too.

```kotlin
fun getRouteSecret(): DeviceRoute
```

### getRun(id)

One run trace

```kotlin
fun getRun(id: String): Unit
```

### getRuntimeHistory()

The daemon's memory and goroutines now and over the last day

Sampled every five minutes and kept for a day, so a slow leak shows on the Diagnostics page. Resets when the daemon restarts.

```kotlin
fun getRuntimeHistory(): RuntimeHistory
```

### getSettings()

Get settings

```kotlin
fun getSettings(): JsonObject
```

### getSharedChat(token)

A shared chat's page, for anyone on the network with the link (#1585)

Needs no sign-in; the link is the proof. Not reachable from outside the home network. Each opening from another computer is recorded in what left this computer (kind shared_chat).

```kotlin
fun getSharedChat(token: String): SharedChat
```

### getSource()

AGPL corresponding-source offer

```kotlin
fun getSource(): SourceOffer
```

### getSwarm(id)

One swarm

With its agents, their status, and what they're waiting on.

```kotlin
fun getSwarm(id: String): Swarm
```

### getTask(id)

One task

```kotlin
fun getTask(id: String): Task
```

### getToolAccess()

Who gets each connected source's tools (Admin)

A source not listed is everyone's. Sources are webapi:<id>, mcp:<id> and, for a knowledge source, knowledge:<id>.

```kotlin
fun getToolAccess(): ToolAccessList
```

### getToolPage(id, page)

A page a tool answered with, to show in a frame

One of a message's meta.pages (#587, contract 1.216). It holds the page's address and what its tool was asked and answered, which the page is told over MCP Apps (2026-01-26). The page is read from its source each time, so a source that's gone or can't start has none.

```kotlin
fun getToolPage(id: String, page: String): ToolPage
```

### getTopicAttempts(id, days)

A profile's off-topic attempts (#345)

What an Enforce profile held, or whose answer it replaced, over the last days (30 by default, up to 365), kept as run records are.

```kotlin
fun getTopicAttempts(id: String, days: Long? = null): Unit
```

### getTrainingJob(id)

One training job

```kotlin
fun getTrainingJob(id: String): TrainingJob
```

### getUpdates()

Whether a newer Toskar is out, from the daily check of toskar.ai

Release builds installed from a download check https://toskar.ai/releases/latest.json once a day, while the `update_check` setting is on. The App Store edition, the copy the desktop app runs (`TOSKAR_UPDATE_CHECK=off`), and development builds don't check, and say `supported` false.

```kotlin
fun getUpdates(): UpdateStatus
```

### getVersion()

Application version

```kotlin
fun getVersion(): VersionResponse
```

### getVideoSetup()

What video generation has installed, the models on offer, and any setup in progress

```kotlin
fun getVideoSetup(): ImageSetup
```

### handBackChatBrowser(id, body)

Hand the page back to Toskar

Toskar reads the page again and goes on. It also answers browser.handover, the tool Toskar asks for help with (contract 1.177).

```kotlin
fun handBackChatBrowser(id: String, body: HandBackChatBrowserRequest? = null): BrowserView
```

### importChats(body, preview, chats, projectId, projects)

Import chats from ChatGPT, Claude, or Open WebUI (#1359)

The body is the export file itself, ChatGPT's or Claude's .zip (or the conversations.json in it) or Open WebUI's .json, up to 4 GB. It's read on this computer. With preview=true it answers with what's in it and saves nothing. Otherwise it saves the chats at the indices the preview gave (chats, comma-separated; all when empty) as the caller's own, with their dates, marked with imported_from, in project_id when given (contract 1.145).

Parameters:

- `chats`: Comma-separated indices from the preview
- `projects`: Make the export's projects the caller's, reusing one with the same name; chats the export puts in a project go in it unless project_id names another (#1578, contract 1.155)

```kotlin
fun importChats(body: ByteArray, preview: Boolean? = null, chats: String? = null, projectId: String? = null, projects: Boolean? = null): JsonElement?
```

### importModel(body, filename, displayName, id)

Add a model from a GGUF file

A path on this computer as JSON, copied into the models folder (the default; progress comes as model.download events) or used in place with in_place, or the file itself as an application/octet-stream body with filename in the query. The header and tensor bounds are checked first (#467).

Parameters:

- `filename`: For an upload, the file's name, ending in .gguf

```kotlin
fun importModel(body: ImportModelRequest, filename: String? = null, displayName: String? = null, id: String? = null): ImportedModel
```

### installCloning()

Install voice cloning (#1319)

Starts installing VoxCPM2 (Apache-2.0) in the background: its program, then the model, about 3 GB; MLX on Apple silicon, PyTorch elsewhere. GET /api/v1/speech/voices shows how it's going. Admins only (contract 1.160).

```kotlin
fun installCloning(): VoiceSettings
```

### installConnectorHelper(id)

Install, update, or repair the program a service runs on this computer, such as a Reolink camera's reolink-cli (#1559)

Downloads the pinned release from its maker, checks it against the checksum Toskar was built with, installs it in Toskar's runtimes folder, and starts what it needs. Answers with the service's status, whose `helper` says how it is now.

```kotlin
fun installConnectorHelper(id: String): ConnectorStatus
```

### installKitten()

Install Kitten TTS 2 mini (#1304)

Starts installing Kitten TTS 2 mini (Apache-2.0) in the background: its program, then its voices. GET /api/v1/speech/voices shows how it's going. Admins only (contract 1.112).

```kotlin
fun installKitten(): VoiceSettings
```

### installModel(id, body, wait, nodeId)

Download a catalog model, here or on a paired computer

```kotlin
fun installModel(id: String, body: InstallModelRequest? = null, wait: String? = null, nodeId: String? = null): ModelInstall
```

### installModelFromURL(body, wait)

Download a GGUF from a URL, or an MLX model from its Hugging Face repository

Parameters:

- `wait`: true waits for the download to finish

```kotlin
fun installModelFromURL(body: InstallFromURLRequest, wait: String? = null): ModelInstall
```

### installRuntime(id)

Install a runtime, such as llamacpp

```kotlin
fun installRuntime(id: String): RuntimeInstall
```

### invitePortalVisitor(id, body)

Invite a visitor to a portal by name (#205)

Answers with the visitor and their one-time link (path /p/<slug>?invite=<token>, good for a week).

```kotlin
fun invitePortalVisitor(id: String, body: InvitePortalVisitorRequest): InvitedVisitor
```

### joinNetwork(body)

Join this computer to the network of the computer that made a join token

Verifies the server's key against the fingerprint before proving the token, which never leaves this computer. Safe to repeat; refuses to switch networks while paired.

```kotlin
fun joinNetwork(body: JoinNetworkRequest): JoinResult
```

### leaveNetwork()

Leave the network, telling each paired computer, and forget them all

Models, settings, and this computer's identity stay.

```kotlin
fun leaveNetwork(): LeaveResult
```

### leaveProject(id)

Leave a project shared with the caller

The caller's chats move out of it and stay theirs.

```kotlin
fun leaveProject(id: String): Unit
```

### listAIs()

Specialized AIs

```kotlin
fun listAIs(): List<SpecializedAI>
```

### listAnimalAlerts()

The cameras that can tell about animals, and each one's alert (#1508)

The connected cameras that say when they notice motion. An alert is an automation with an alert; model is the one that looks at the pictures. Admins only (contract 1.165).

```kotlin
fun listAnimalAlerts(): AnimalAlerts
```

### listAPIKeys()

API keys, without their secrets

```kotlin
fun listAPIKeys(): List<APIKey>
```

### listAutomationRuns(id, before, limit)

A page of an automation's runs, newest first

Parameters:

- `before`: The id of the last run already shown; the page starts after it
- `limit`: Runs per page, 1 to 100 (default 20)

```kotlin
fun listAutomationRuns(id: String, before: String? = null, limit: Long? = null): AutomationRunsPage
```

### listAutomations()

Automations with their last result

```kotlin
fun listAutomations(): List<Automation>
```

### listBenchmarks()

List recent benchmark jobs

```kotlin
fun listBenchmarks(): List<BenchmarkJob>
```

### listBenchmarkWorkloads()

List benchmark workload categories

```kotlin
fun listBenchmarkWorkloads(): List<JsonObject>
```

### listCaches()

Caches with their declared policies and sizes

```kotlin
fun listCaches(): List<CacheInfo>
```

### listCameraMotions()

The connected cameras that turn, and how (#1476)

Admins only (contract 1.166). A camera that doesn't answer is left out.

```kotlin
fun listCameraMotions(): CameraMotions
```

### listComfyWorkflows()

Saved ComfyUI workflows, without their graphs (Admin)

```kotlin
fun listComfyWorkflows(): ComfyWorkflows
```

### listConnectors()

List connected services and their status. Secret values are never returned.

```kotlin
fun listConnectors(): List<ConnectorStatus>
```

### listConversationArtifacts(id)

Files attached to or made in a conversation

```kotlin
fun listConversationArtifacts(id: String): List<Artifact>
```

### listConversationMessages(id)

Messages of a conversation, with sources, steps, and files

```kotlin
fun listConversationMessages(id: String): List<Message>
```

### listConversations(projectId, swarmId)

List conversations

Parameters:

- `projectId`: Only the chats in this project (contract 1.87,
- `swarmId`: A swarm's chats: its coordinator's and its agents' (contract 1.88, #1135). Without it, agents' chats are left out.

```kotlin
fun listConversations(projectId: String? = null, swarmId: String? = null): List<Conversation>
```

### listDataMeanings(id)

What words mean in a data source, as Toskar saved them

```kotlin
fun listDataMeanings(id: String): List<DataMeaning>
```

### listDataMeaningVersions(id, term)

What a word in a data source meant before, newest first

```kotlin
fun listDataMeaningVersions(id: String, term: String? = null): List<DataMeaningVersion>
```

### listDevices(kind)

The connected services' devices, by kind (#586)

```kotlin
fun listDevices(kind: String? = null): Unit
```

### listEgress(conversationId, limit)

What left this computer, newest first

```kotlin
fun listEgress(conversationId: String? = null, limit: Long? = null): List<EgressRecord>
```

### listExamples(id)

Training examples and their statistics

Parameters:

- `id`: Specialized AI id

```kotlin
fun listExamples(id: String): TrainingExamples
```

### listFeatures()

Each feature and what it still needs (#1355)

One-step setup's check: every feature (voice, the door, pictures, clips, seeing pictures, knowledge by meaning, automations that use tools, training), whether it works here now, and for each thing it needs what would set it up, or why nothing here can. Admins only (contract 1.119).

```kotlin
fun listFeatures(): List<Feature>
```

### listFolders(path)

The folders in a folder on this computer, for choosing one (#1581, contract 1.154)

Admin only. Lists folders, never files; hidden folders are left out. With no path, the home folder.

Parameters:

- `path`: A full path, or one starting with ~

```kotlin
fun listFolders(path: String? = null): FolderList
```

### listJoinTokens()

Join tokens, active and from the last week, without their secrets

```kotlin
fun listJoinTokens(): List<JoinToken>
```

### listKnowledgeSources()

Connected knowledge sources

```kotlin
fun listKnowledgeSources(): List<KnowledgeSource>
```

### listLearnedServices()

Which connected services the person uses for what, by their own words (#192, contract 1.195)

```kotlin
fun listLearnedServices(): LearnedServices
```

### listLiveFigures()

Live CPU, memory, and GPU figures for this and paired computers

Each computer's figures now, every few seconds over the last hour (every minute when no model is loaded), and per-minute averages over the last day. A figure a computer can't give, such as GPU temperature on a Mac, is left out rather than reported as 0. A paired computer that doesn't answer within 5 seconds is left out.

```kotlin
fun listLiveFigures(): List<LiveFigures>
```

### listLogs()

List diagnostic log files

```kotlin
fun listLogs(): List<LogFile>
```

### listMCPServers()

List MCP tool sources with status, tools, and masked values. Secret values are never returned.

```kotlin
fun listMCPServers(): List<MCPServer>
```

### listMemories()

Memories and the categories they can have

```kotlin
fun listMemories(): MemoryList
```

### listModelLicenseAcceptances()

Who accepted which model's license terms, and when

Every time someone accepted a catalog model's license terms in Toskar, newest first, kept after the model is removed (#593, contract 1.103). For Admins.

```kotlin
fun listModelLicenseAcceptances(): List<LicenseAcceptance>
```

### listModels()

List catalog and installed models

```kotlin
fun listModels(): List<Model>
```

### listMyDevices()

Your connected devices (#206)

The phones, tablets, and TVs connected as the request's person, whatever their role.

```kotlin
fun listMyDevices(): List<MyDevice>
```

### listNodes()

List local and discovered computers

```kotlin
fun listNodes(): List<JsonObject>
```

### listNotificationDestinations()

Email and webhook destinations. Passwords and signing secrets are never returned.

```kotlin
fun listNotificationDestinations(): List<NotificationDestination>
```

### listNotifications(unread, limit, category)

List notifications that were not dismissed, newest first

Parameters:

- `unread`: 1 lists unread notifications only
- `category`: automation, approval, model, training, health, or system

```kotlin
fun listNotifications(unread: String? = null, limit: Long? = null, category: String? = null): NotificationList
```

### listPeople(role, disabled)

Everyone who uses this Toskar (Admins and the Owner)

Parameters:

- `role`: Only people with this role (#592).
- `disabled`: true for only disabled people, false for only active ones.

```kotlin
fun listPeople(role: String? = null, disabled: Boolean? = null): List<Person>
```

### listPerformance(sort, order, limit)

List generation performance samples

```kotlin
fun listPerformance(sort: String? = null, order: String? = null, limit: Long? = null): List<JsonObject>
```

### listPortalConversations(id)

A portal's visitors' conversations (#205)

Newest first, for Admins. A Members only portal's chats are each Member's own, so they aren't here.

```kotlin
fun listPortalConversations(id: String): List<PortalConversation>
```

### listPortalMessages(id, cid)

One visitor's conversation, to read (#205)

```kotlin
fun listPortalMessages(id: String, cid: String): List<PortalMessage>
```

### listPortals()

Chat portals (#205)

Every portal, for Admins and the Owner.

```kotlin
fun listPortals(): List<Portal>
```

### listPortalVisitors(id)

A portal's invited visitors (#205)

```kotlin
fun listPortalVisitors(id: String): List<Person>
```

### listPrivateItems()

Your private items, pinned first, then what changed last (#453)

```kotlin
fun listPrivateItems(): List<PrivateItem>
```

### listProfiles()

List AI profiles

```kotlin
fun listProfiles(): List<JsonObject>
```

### listProjectChats(id)

Every person's chats in a project

Newest first, for anyone in the project (contract 1.174,

```kotlin
fun listProjectChats(id: String): List<ProjectChat>
```

### listProjectMembers(id)

Who a project can be shared with

Every Member, Admin, and the Owner but the caller, with the access each has now, empty for none. For the person who made the project (contract 1.174,

```kotlin
fun listProjectMembers(id: String): List<ProjectMember>
```

### listProjects()

The caller's projects

Newest activity first, with how many chats each has (contract 1.87,

```kotlin
fun listProjects(): List<Project>
```

### listRunningModels()

Loaded model instances on this and paired computers

```kotlin
fun listRunningModels(): List<RunningModelView>
```

### listRuns(conversationId, limit)

Recent run traces, newest first

```kotlin
fun listRuns(conversationId: String? = null, limit: Long? = null): Unit
```

### listRuntimes()

Runtimes and whether each is installed

```kotlin
fun listRuntimes(): List<RuntimeInfo>
```

### listSharedBenchmarks()

The benchmarks shared with the community from this computer

Newest first, each with exactly what was sent (contract 1.194, #964). Admins only.

```kotlin
fun listSharedBenchmarks(): List<SharedBenchmark>
```

### listSharedChats()

The caller's chats that are shared now, newest first (#1824, contract 1.221)

```kotlin
fun listSharedChats(): List<SharedChatLink>
```

### listSharedLists()

The shared lists

Every list with its items, the shopping list first. Every Member and up reads and changes all of them (contract 1.175,

```kotlin
fun listSharedLists(): List<SharedList>
```

### listSwarms(projectId)

The caller's swarms

Newest first (contract 1.88,

Parameters:

- `projectId`: Only this project's swarms.

```kotlin
fun listSwarms(projectId: String? = null): List<Swarm>
```

### listTasks()

Recent tasks

```kotlin
fun listTasks(): List<Task>
```

### listToolRuns(toolId, conversationId, limit)

Audited tool calls, newest first; records expire with run records

```kotlin
fun listToolRuns(toolId: String? = null, conversationId: String? = null, limit: Long? = null): List<ToolRun>
```

### listTools()

Every tool's descriptor, with whether it is on, its health, and the profiles that allow it

```kotlin
fun listTools(): List<ToolDescriptor>
```

### listTrainingJobs(aiId)

Training jobs

```kotlin
fun listTrainingJobs(aiId: String? = null): List<TrainingJob>
```

### listWebAPIs()

Web APIs turned into tools, with their operations (#1139); Admin

```kotlin
fun listWebAPIs(): WebAPIList
```

### lockPrivate()

Lock your private items now, on every device (#453)

```kotlin
fun lockPrivate(): PrivateStatus
```

### makeAutomationHook(id)

Make a webhook trigger's link

Returns a new token, the only time it's shown; only its hash is kept. The old link stops working.

```kotlin
fun makeAutomationHook(id: String): HookLink
```

### manageSubscription()

The billing page for the subscription bought here (#639)

Answers {url}, Stripe's billing page for the subscription bought in Settings: change the card, download receipts, cancel. Admins only. 409 SUBSCRIPTION_IN_APP_ONLY in the Mac App Store's copy; 404 SUBSCRIPTION_NONE when none was bought here (one bought in the Toskar app is managed in the device's store); 502 BILLING_UNAVAILABLE.

```kotlin
fun manageSubscription(): Unit
```

### markNotificationsRead(body)

Mark notifications read; no ids marks all of them

```kotlin
fun markNotificationsRead(body: MarkNotificationsReadRequest? = null): Unit
```

### markOnTopic(id, aid)

Mark an off-topic attempt as on topic (#345)

Adds its message to the profile's example questions and forgets the attempts with that message.

```kotlin
fun markOnTopic(id: String, aid: String): Unit
```

### mcpGallery(redirectBase)

Gallery entries, with programs that are missing and sources already added

Parameters:

- `redirectBase`: The address the browser reaches Toskar at, for the redirect_uri of an entry whose sign-in needs an app of your own (contract 1.168)

```kotlin
fun mcpGallery(redirectBase: String? = null): Unit
```

### mcpImportCandidates()

MCP servers set up in other apps on this computer, with secret values hidden

```kotlin
fun mcpImportCandidates(): Unit
```

### mcpOAuthCallback()

Where a tool source's sign-in returns; shows a page that says how it went

```kotlin
fun mcpOAuthCallback(): Unit
```

### mcpServer(body)

Toskar's MCP server (Streamable HTTP, JSON-RPC). Tools ask_local_ai, list_local_models, search_my_knowledge, run_swarm.

Checked like /v1. A request with an Origin header from another site is refused. run_swarm ({prompt, mode?, profile?}) runs a question swarm and returns its answer and the coordinator chat's id and link, /chat?c=<id>; it needs the member role (#1135, contract 1.88).

```kotlin
fun mcpServer(body: JsonObject? = null): Unit
```

### mcpServerDelete()

End an MCP session

```kotlin
fun mcpServerDelete(): Unit
```

### mcpServerGet()

Not supported; the server does not open a stream

```kotlin
fun mcpServerGet(): Unit
```

### mcpServerLogs(id)

Recent log lines of a tool source

```kotlin
fun mcpServerLogs(id: String): Unit
```

### mcpServerPrompts(id)

The tool source's ready-made prompts

```kotlin
fun mcpServerPrompts(id: String): Unit
```

### mcpServerResources(id)

The tool source's resources

```kotlin
fun mcpServerResources(id: String): Unit
```

### mcpShare()

The address and command other apps use to reach Toskar's MCP server

```kotlin
fun mcpShare(): Unit
```

### modelsFit()

How well each catalog model fits this computer

```kotlin
fun modelsFit(): List<ModelsFit>
```

### modelStore()

The model store's front page for this computer

Shelves of models: Hugging Face's rankings, left out what doesn't run here, and the models tested with Toskar. Reads from Hugging Face, kept for an hour; without it, live is false and only tested models are there (#593, contract 1.79).

```kotlin
fun modelStore(): ModelStore
```

### moveCamera(body)

Turn a camera a step or to a saved position, save or remove a position, or have it follow what it sees (#1476)

Admins only (contract 1.166). A step turns the camera for half a second, and always stops it.

```kotlin
fun moveCamera(body: CameraMoveInput): Unit
```

### moveSubscription()

Move the subscription bought here onto this computer (#1257)

When the relay says the Stripe subscription bought here is tied to another route (subscription.error SUBSCRIPTION_IN_USE), as after restoring this computer's data on a new one, this moves it here. Toskar sends the relay the token it kept, which may be the old route's; without one, the relay moves it only once the old route has been quiet for 3 days. Turns access from anywhere on. Admins only. 404 SUBSCRIPTION_NONE; 409 SUBSCRIPTION_OWN_RELAY; 403 MOVE_NEEDS_COMPUTER; 429 MOVE_TOO_SOON; 502 MOVE_FAILED or RELAY_UNREACHABLE.

```kotlin
fun moveSubscription(): Unit
```

### myCarAvatar()

Your own avatar as the car shows it (apps

CarPlay can't draw SVG, so the computer draws your own avatar's loops for its voice screen: 10 frames while listening, 8 while thinking and 6 while answering, each a 240-pixel PNG in base64, posed as the phone poses it. Paired devices may use it (contract 1.141).

```kotlin
fun myCarAvatar(): CarAvatar
```

### oidcCallback(state, code)

Where the provider sends people back (#206)

Checks the state against this browser's cookie, swaps the code for an ID token and checks it, signs the browser in, and redirects to the path it started from. A failure redirects to /?oidc_error= failed, refused, disabled, or unavailable.

```kotlin
fun oidcCallback(state: String? = null, code: String? = null): Unit
```

### ollamaChat()

Ollama-compatible chat

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Answered through /v1/chat/completions, so Auto and profiles behave the same. Streams a JSON object per line unless stream is false. Images, format (json or a JSON schema), think, and options (temperature, top_p, top_k, min_p, seed, num_predict, stop) are passed on; an app's tools reach the model on raw:<model>. A model name's :latest is ignored.

```kotlin
fun ollamaChat(): ByteArray
```

### ollamaCopy()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```kotlin
fun ollamaCopy(): JsonObject
```

### ollamaCreate()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```kotlin
fun ollamaCreate(): JsonObject
```

### ollamaDelete()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```kotlin
fun ollamaDelete(): JsonObject
```

### ollamaEmbed()

Ollama-compatible embeddings

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Embeds input (a string or strings) with the embedding model knowledge uses; /api/embeddings takes the older prompt and answers {embedding}. With none installed it answers 400.

```kotlin
fun ollamaEmbed(): JsonObject
```

### ollamaEmbeddings()

Ollama-compatible embeddings, older form

Ollama's API (#1356, contract 1.120). One prompt, answered as {embedding}, with the embedding model /api/embed uses.

```kotlin
fun ollamaEmbeddings(): JsonObject
```

### ollamaGenerate()

Ollama-compatible completion

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. A prompt with an optional system prompt and images, answered as /api/chat answers; an empty prompt answers done_reason load.

```kotlin
fun ollamaGenerate(): ByteArray
```

### ollamaPs()

Ollama-compatible running models

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Toskar starts and stops models itself, so the list is empty.

```kotlin
fun ollamaPs(): JsonObject
```

### ollamaPull()

Ollama model management

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Downloads nothing: a name /api/tags lists answers status success, and any other answers 404, with the names to pick from in its error (#1463).

```kotlin
fun ollamaPull(): JsonObject
```

### ollamaPush()

Ollama model management

Ollama's API (#1356, contract 1.120). Answers 403: Toskar manages its models on its Models page.

```kotlin
fun ollamaPush(): JsonObject
```

### ollamaShow()

Ollama-compatible model details

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Capabilities are completion and vision for auto and profiles, and completion and tools for raw: and swarm: models; an unknown model answers 404.

```kotlin
fun ollamaShow(): JsonObject
```

### ollamaTags()

Ollama-compatible model list

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. Lists auto, each profile, and what else the key may ask for, as /v1/models does.

```kotlin
fun ollamaTags(): JsonObject
```

### ollamaVersion()

Ollama API version

Ollama's API, for apps that offer only Ollama (#1356, contract 1.120). Keys and permissions are as on /v1/chat/completions, and errors are Ollama's {"error": message}. The Ollama API version these endpoints follow.

```kotlin
fun ollamaVersion(): JsonObject
```

### openaiChatCompletions(body)

OpenAI-compatible chat completions

temperature and max_tokens apply to the calls that write the answer (#70). The toskar object asks for memory, knowledge, tools, effort, and placement, within what the API key allows. yggdrasil, its name from before the rename, works too; toskar wins when both are sent. Responses carry the answer's extension fields under both names.

```kotlin
fun openaiChatCompletions(body: OpenaiChatCompletionsRequest): OpenAIChatCompletion
```

### openaiCompletions(body)

OpenAI-compatible text completions, for editors' autocomplete

Goes on from the prompt with a model on this computer, with no chat template (#1119, contract 1.172). With a suffix, the model writes what belongs between prompt and suffix, when its entry in /v1/models has fill_in_the_middle. Always raw: model is raw:<model id>, and the key needs raw access, as on /v1/chat/completions. OpenAI's other sampling fields apply too.

```kotlin
fun openaiCompletions(body: OpenaiCompletionsRequest): OpenAICompletion
```

### openaiEmbeddings(body)

OpenAI Embeddings

Embeds input with the installed embedding model, the one knowledge search uses (#1357, contract 1.125), whatever model the request names. input is a string or a list of up to 2048 strings; token arrays are refused. encoding_format is float (the default) or base64 (little-endian float32s). dimensions, when given, must be the model's own. usage counts about four characters a token.

```kotlin
fun openaiEmbeddings(body: OpenaiEmbeddingsRequest): Unit
```

### openaiListModels()

OpenAI-compatible model list

auto, each profile as profile:<id>, each profile whose strategy is swarm as swarm:<id> (#1135, contract 1.88), and each deployed specialized AI as sai:<slug>.

```kotlin
fun openaiListModels(): OpenAIModelList
```

### openaiResponses(body)

OpenAI Responses, for coding agents

OpenAI's Responses format, driving a chat model on this computer directly with the request's own tools, as raw:<model> does on /v1/chat/completions (#843, contract 1.73). model is a model id, with or without raw:. instructions, input (a string, or messages with input_text, input_image, and output_text parts, function_call, and function_call_output items; reasoning items are left out), function tools, tool_choice, max_output_tokens, temperature, top_p, and parallel_tool_calls are converted to the model's Chat Completions and back. Toskar keeps no responses, so previous_response_id is refused: send the whole conversation, as with store set to false. With stream, the answer comes as the response.* events, each with a sequence_number. Needs raw access, as raw:<model> does. model swarm:<profile> (#1135, contract 1.88) spreads a request with tools to the least busy of the profile's swarm models and computers, as raw, and runs a full swarm for one without, answering with the coordinator's answer after a reasoning item of its progress.

```kotlin
fun openaiResponses(body: OpenaiResponsesRequest): Unit
```

### openaiSpeech(body)

OpenAI audio speech

Reads input (at most 4096 characters) aloud in the voice live voice speaks with (#1357, contract 1.125), a sentence at a time, whatever model the request names. voice is a Kokoro, Piper, or Kitten voice; OpenAI's names, such as alloy, mean the language's own voice. response_format pcm answers raw 24 kHz 16-bit little-endian PCM; every other format, mp3 included, answers WAV, with Content-Type audio/wav.

```kotlin
fun openaiSpeech(body: OpenaiSpeechRequest): ByteArray
```

### openaiTranscriptions(body)

OpenAI audio transcriptions

Turns a recording into text with Whisper on this computer, at the quality voice mode hears with (#1357, contract 1.125), whatever model the request names. Multipart: file (at most 25 MB, any format ffmpeg reads), language (a hint such as en; empty detects it), and response_format, which is json (the default), text, verbose_json (with language, duration, and segments), srt, or vtt.

```kotlin
fun openaiTranscriptions(body: OpenaiTranscriptionsRequest): Unit
```

### outboundPairing(code)

The offer this computer made for a code

```kotlin
fun outboundPairing(code: String): PairingOffer
```

### pairDevice(body)

A phone exchanges the code for its own key (no key needed; local network only)

```kotlin
fun pairDevice(body: PairDeviceRequest): PairedDevice
```

### pairNode(body)

Offer to pair with a discovered computer

```kotlin
fun pairNode(body: PairNodeRequest): PairingSession
```

### parseAutomation(body)

Read a request such as "every morning at 8, tell me if the price is below $500" into an automation

```kotlin
fun parseAutomation(body: ParseAutomationRequest): AutomationRequest
```

### parseMCP(body)

Read pasted settings, a web address, or a command line into server specs and what each still needs

```kotlin
fun parseMCP(body: ParseMCPRequest? = null): Unit
```

### pauseAutomation(id)

Pause an automation

```kotlin
fun pauseAutomation(id: String): Automation
```

### peekInvite(token)

What a one-time sign-in link is for (#206)

```kotlin
fun peekInvite(token: String): Invite
```

### pendingPairings()

Pairing offers waiting for approval on this computer

```kotlin
fun pendingPairings(): List<PairingOffer>
```

### peopleActivity(person, limit)

Who changed whom (#592)

Newest first. Adding, changing, disabling, removing, setting passwords, making links, and revoking keys and devices; never a password.

Parameters:

- `person`: Only entries by or about this person.
- `limit`: At most this many, 100 by default and 500 at most.

```kotlin
fun peopleActivity(person: String? = null, limit: Long? = null): List<ActivityEntry>
```

### personCapabilities(id)

What one person may use (#589)

```kotlin
fun personCapabilities(id: String): PersonCapabilities
```

### personDevices(id)

A person's connected devices (#592)

```kotlin
fun personDevices(id: String): List<APIKey>
```

### personKeys(id)

A person's API keys, other than their devices (#592)

```kotlin
fun personKeys(id: String): List<APIKey>
```

### personLink(id)

A new one-time link for a person; a reset link once they have a sign-in

```kotlin
fun personLink(id: String): InviteLink
```

### pickVoicePersona(body)

Pick the voice persona you're read aloud in (#1319)

Your own choice, whatever your role; an empty id goes back to each language's own voice (contract 1.129).

```kotlin
fun pickVoicePersona(body: PickVoicePersonaRequest): VoicePersonas
```

### portalVisitorLink(id, vid)

A new link for an invited visitor (#205)

Replaces any link they haven't used.

```kotlin
fun portalVisitorLink(id: String, vid: String): VisitorLink
```

### previewAutomation(body)

Check an automation and show its next runs without saving it

```kotlin
fun previewAutomation(body: AutomationInput): AutomationPreview
```

### previewBenchmarkShare(id)

What sharing a finished benchmark would send, model by model

Sends nothing (contract 1.194, #964). Admins only.

```kotlin
fun previewBenchmarkShare(id: String): List<BenchmarkShare>
```

### previewModelFromURL(body)

What a download from a URL would bring, without downloading it

The file and its size (and its vision projector's) from the repository, the free space where models are kept, whether it's already a model here, and copies of the same file other apps have (by name, Ollama's SHA-256 blob, or a large file's exact size), which can be added where they are instead (#611).

```kotlin
fun previewModelFromURL(body: InstallFromURLRequest): URLPreview
```

### previewWebAPI(body)

Read an OpenAPI description and list the operations it would make into tools

```kotlin
fun previewWebAPI(body: PreviewWebAPIRequest): WebAPISpec
```

### putDataMeaning(id, body)

Save what a word means in a data source, replacing what it meant

```kotlin
fun putDataMeaning(id: String, body: DataMeaningInput): DataMeaning
```

### putLicense(xToskarShell, body)

Set Toskar Pro's trial or Unlock (the desktop app only)

Only the Toskar Pro desktop app on this computer, with the `X-Toskar-Shell` secret it started Core with (`TOSKAR_SHELL_SECRET`). Anything else gets 403 `SHELL_ONLY`.

```kotlin
fun putLicense(xToskarShell: String, body: PutLicenseRequest): License
```

### putModelRating(id, body)

Rate a model 1–5 stars, and share the rating with the community or keep it on this computer

Sharing sends the stars, tags, model identity, hardware class, a random rating ID, and the app version to the ratings service. `share` false withdraws a rating that was shared. A 502 means the rating was saved here but the service could not be reached.

```kotlin
fun putModelRating(id: String, body: PutModelRatingRequest): ModelRating
```

### putRelayToken()

Hand over a subscription's relay token (#456)

Body {token, enable}. token is the route token the app got for this computer by exchanging a store receipt with Toskar's relay; the computer keeps it and registers and keeps its tunnel there. A paired device may send it, from home or through the remote listener. enable also turns access from anywhere on, and needs an Admin (403 ROLE_REQUIRED). Answers state: the relay client's state, or off. 400 RELAY_TOKEN_INVALID for a token that isn't for this computer's route, has expired, or the relay doesn't take (the computer asks it first; RELAY_UNREACHABLE when it can't), RELAY_TOKEN_SHORTER for one that ends before the token in use while that one still works (#1258), RELAY_TOKEN_NOT_NEEDED when an organization's relay is set.

```kotlin
fun putRelayToken(): Unit
```

### putSettings(body)

Update settings (same as PATCH)

```kotlin
fun putSettings(body: JsonObject): JsonObject
```

### qualityResults()

Toskar's public quality results

What Toskar's test runs have measured, per model, computer, and date, from the public dataset, kept for an hour. No ranking or overall score. Scores are comparable within one method_version. Without the dataset, live is false and results is empty (#593, contract 1.80).

```kotlin
fun qualityResults(): QualityResults
```

### readAloud(body)

Read text aloud on this computer; the audio is kept as a file in the chat

```kotlin
fun readAloud(body: ReadAloudRequest): SpokenText
```

### readListedPlugin(body, lang)

Download a plugin of the directory and read it, without running it

The file comes from its maker's GitHub release, and is kept only with the SHA-256 the registry lists. The answer is what POST /api/v1/mcp/bundles gives for a file, and it is added the same way. Admin (#587, contract 1.217).

Parameters:

- `lang`: The language to describe it in, such as pt-BR, when the file has a translation near it (contract 1.222)

```kotlin
fun readListedPlugin(body: ReadListedPluginRequest, lang: String? = null): MCPBundle
```

### readMCPBundle(body, lang)

Read an MCP bundle (.mcpb), without running it

The body is the file, up to 512 MB. The answer says what it is, the settings to ask for, and the id to add it with, POST /api/v1/mcp/servers. It is kept for an hour. Admin (#587, contract 1.210).

Parameters:

- `lang`: The language to describe it in, such as pt-BR, when the file has a translation near it (contract 1.222)

```kotlin
fun readMCPBundle(body: ByteArray, lang: String? = null): MCPBundle
```

### readPageResource(id, page, body)

Read a resource of a page's source for it

```kotlin
fun readPageResource(id: String, page: String, body: ReadPageResourceRequest): MCPResourceResult
```

### receivePairingOffer(body)

Receive a pairing offer from another computer

```kotlin
fun receivePairingOffer(body: PairingOffer): PairingSession
```

### recommendModels(purpose)

Recommended models for this computer

Parameters:

- `purpose`: What the model is for, such as chat or coding

```kotlin
fun recommendModels(purpose: String? = null): Recommendation
```

### refreshKnowledgeSource(id)

Reindex a source; a failure is recorded on the source

```kotlin
fun refreshKnowledgeSource(id: String): KnowledgeSource
```

### refreshNodes()

Look for computers again

```kotlin
fun refreshNodes(): OK
```

### registerPush(body)

Register this device's push handle

A paired phone or tablet gives the sealed handle the push relay made from its push token. Only a paired device's key may; another gets PUSH_DEVICE_ONLY. The computer never sees the token. Disconnecting the device ends its pushes.

```kotlin
fun registerPush(body: RegisterPushRequest): PushStatus
```

### removeClonedVoice(id)

Delete a voice made from a recording (#1319)

Deletes the voice and its recording; a language set to it goes back to automatic. Admins only (contract 1.160).

```kotlin
fun removeClonedVoice(id: String): VoiceSettings
```

### removeCloning()

Remove voice cloning (#1319)

Deletes its program and model; the voices made are kept and read in their languages' automatic voices until it's installed again. Admins only (contract 1.160).

```kotlin
fun removeCloning(): VoiceSettings
```

### removeDoneSharedListItems(id)

Remove every checked-off item for good

```kotlin
fun removeDoneSharedListItems(id: String): Unit
```

### removeImageModel(id)

Delete an installed image model to free its space

```kotlin
fun removeImageModel(id: String): ImageSetup
```

### removeImportedChats(source)

Remove your imported chats (#1359)

Deletes the caller's chats imported from source (chatgpt, claude, openwebui), or all imported chats when source is left out. Chats of their own stay.

```kotlin
fun removeImportedChats(source: String? = null): ChatImports
```

### removeKitten()

Remove Kitten TTS 2 mini (#1304)

Deletes its program and voices; the languages it read go back to their automatic voices. Admins only (contract 1.112).

```kotlin
fun removeKitten(): VoiceSettings
```

### removeMCPServer(id)

Stop a tool source, remove its tools, and delete its stored secrets

```kotlin
fun removeMCPServer(id: String): Unit
```

### removePerson(id, body, transferTo)

Remove a person (#592)

Revokes their keys and devices, signs them out, and deletes their data or gives it to transfer_to. Nobody removes themselves or the Owner, and only the Owner removes Admins. The body's confirm must be their name.

Parameters:

- `transferTo`: A person to give their chats, memories, automations, files, and notifications to, instead of deleting them.

```kotlin
fun removePerson(id: String, body: RemovePersonRequest, transferTo: String? = null): Unit
```

### removePortalVisitor(id, vid)

Remove an invited visitor (#205)

They're disabled and signed out at once.

```kotlin
fun removePortalVisitor(id: String, vid: String): Unit
```

### removePrivatePassphrase()

Keep your private items without a passphrase (#453)

```kotlin
fun removePrivatePassphrase(): PrivateStatus
```

### removeProjectFile(id, name)

Remove a file from a project

```kotlin
fun removeProjectFile(id: String, name: String): Unit
```

### removeReolinkCamera(camera)

Remove a camera beside the connection's (#1476)

```kotlin
fun removeReolinkCamera(camera: String): ConnectorStatus
```

### removeSharedListItem(id, item)

Remove an item for good

```kotlin
fun removeSharedListItem(id: String, item: String): Unit
```

### removeVideoModel(id)

Delete an installed video model to free its space

```kotlin
fun removeVideoModel(id: String): ImageSetup
```

### replaceMCPServer(id, body)

Change how a tool source is reached, then check it. Blank secret values keep the stored ones.

```kotlin
fun replaceMCPServer(id: String, body: ReplaceMCPServerRequest? = null): Unit
```

### resetApp(body, deleteModels)

Reset application to defaults

Clears chats, custom profiles, tasks, and API keys; restores settings and built-in profiles. Downloaded models and runtimes are kept unless delete_models is true. The client should clear local UI state and restart onboarding. Not reversible.

```kotlin
fun resetApp(body: ResetAppRequest? = null, deleteModels: String? = null): JsonObject
```

### resetProfile(id)

Put a built-in profile back to how Toskar ships it

```kotlin
fun resetProfile(id: String): JsonObject
```

### restoreBackup(body)

Restore a backup (Admin)

Unpacks and checks the backup while Toskar runs. It takes the place of this computer's data at the next start, which is right away with restart_now. What it replaces is kept in a pre-restore folder in the data folder.

```kotlin
fun restoreBackup(body: RestoreInput): RestoreStatus
```

### restoreMemory(body)

Undo every learned change kept after a time

```kotlin
fun restoreMemory(body: RestoreMemoryRequest): MemoryRestored
```

### resumeAutomation(id)

Resume an automation

```kotlin
fun resumeAutomation(id: String): Automation
```

### revokeJoinToken(id)

Revoke an unused join token

```kotlin
fun revokeJoinToken(id: String): JoinToken
```

### revokeNode(id)

Stop trusting a paired computer

```kotlin
fun revokeNode(id: String): Unit
```

### revokePersonDevice(id, key)

Disconnect one of a person's devices (#592)

```kotlin
fun revokePersonDevice(id: String, key: String): Unit
```

### revokePersonKey(id, key)

Revoke one of a person's keys (#592)

```kotlin
fun revokePersonKey(id: String, key: String): Unit
```

### roleCapabilities()

What each role may use (#589)

Every capability in order, each role's, and the defaults each role ships with. The Owner always has everything.

```kotlin
fun roleCapabilities(): RoleCapabilities
```

### rotateAPIKey(id)

Replace a key's secret; the old one stops working

```kotlin
fun rotateAPIKey(id: String): NewAPIKey
```

### rotateNotificationSecret(id)

Replace a webhook's signing secret; the old one stops working

```kotlin
fun rotateNotificationSecret(id: String): DestinationSecret
```

### runAutomation(id)

Run an automation now

```kotlin
fun runAutomation(id: String): AutomationRunInfo
```

### runBackup()

Start a backup now (Admin)

Returns at once with running true; GET /backup shows when it is done. To restore, POST /backup/restore, or toskarctl restore while Toskar is stopped.

```kotlin
fun runBackup(): BackupStatus
```

### runHook(token, body)

Start the automation a webhook link belongs to

The token in the link is the only proof, so this needs no API key. The request body (up to 64 KB, any type) goes to the run as data from the caller, never as instructions. One automation's link takes a call at most every 10 seconds.

```kotlin
fun runHook(token: String, body: String? = null): HookRun
```

### saveComfyWorkflow(body)

Save a ComfyUI workflow, or replace the one with its name (Admin)

graph is the workflow exported from ComfyUI with Workflow › Export (API). Without inputs, they are detected. The name is made lowercase with dashes. A workflow needs a prompt or an image input.

```kotlin
fun saveComfyWorkflow(body: SaveComfyWorkflowRequest): ComfyWorkflow
```

### searchConversations(q, limit)

Find your chats by what was said in them

Matches the words in q, in any case, against the messages of the caller's chats, and answers each chat once, with its newest matching message and the text around the match, newest first (#1365, contract 1.146). A q shorter than 2 characters answers an empty list. With an embedding model installed, chats about the same thing in other words follow, marked by_meaning (#1585, contract 1.151).

```kotlin
fun searchConversations(q: String? = null, limit: Long? = null): List<ChatMatch>
```

### searchKnowledge(body)

Search connected knowledge

```kotlin
fun searchKnowledge(body: SearchKnowledgeRequest): List<KnowledgeHit>
```

### searchPluginDirectory(q, offset)

Search the plugins of the Official MCP Registry (#587, contract 1.217)

From the list toskar.ai makes of the registry once a day, read when this is asked and the copy kept here is over 12 hours old. Only plugins with a file for this kind of computer, 30 at a time, reviewed and most downloaded first. Admin.

Parameters:

- `q`: Words that must all be in its name, title, or description

```kotlin
fun searchPluginDirectory(q: String? = null, offset: Long? = null): PluginDirectory
```

### sendChatBrowserInput(id, body)

Click and type on a page taken over

In order, on the page itself. What is typed is neither kept nor logged (contract 1.177).

```kotlin
fun sendChatBrowserInput(id: String, body: BrowserInputRequest? = null): Unit
```

### sendClientToolResult(body)

Send the result of one of the app's own tools

Answers a tool_call event from a streamed chat sent with client_tools (contract 1.147,

```kotlin
fun sendClientToolResult(body: ClientToolResult): ClientToolAnswered
```

### sendReport()

Send a problem report to Toskar (#588)

Body {product (core, the default, or apps), app, where, code, error, note, email, details, last_stop}. Core scrubs the error and note as it scrubs its own report, adds that report when details is true, and sends it to Toskar's report service (https://toskar.ai/api/report, or TOSKAR_REPORT_URL), which files it as an issue in a private repository, grouped with others for the same error and version. A reply address goes to the Toskar team by email, never into the issue. Answers {status: created or added, number}. Each one is listed in What left this computer as problem_report. Members and paired devices may send. 400 REPORT_INVALID; 403 REPORTS_OFF while problem_reports is off (the default); 429 REPORT_RATE_LIMITED; 502 REPORTS_UNAVAILABLE when the service can't be reached or isn't set up, for the client to send by email instead (contract 1.40).

```kotlin
fun sendReport(): Unit
```

### setAccessRecord(body)

Turn the access record on or off, and set how long it's kept (contract 1.190)

```kotlin
fun setAccessRecord(body: SetAccessRecordRequest): Unit
```

### setAnimalAlert(body)

Turn a camera's animal alert on or off, and set its animals (#1508)

Turning one on also starts downloading a model that can see pictures when none is installed and one fits. Turning it off keeps the automation, paused. Admins only (contract 1.165).

```kotlin
fun setAnimalAlert(body: AnimalAlertSet): AnimalAlerts
```

### setAPIKeyPermissions(id, body)

Change what an API key may ask of the assistant

```kotlin
fun setAPIKeyPermissions(id: String, body: SetAPIKeyPermissionsRequest? = null): Unit
```

### setBackup(body)

Change the backup folder, schedule, how many to keep, or the passphrase (Admin)

The passphrase is stored in the secrets folder and never returned. An empty passphrase keeps the stored one. A schedule other than off needs a passphrase.

```kotlin
fun setBackup(body: SetBackupRequest): BackupStatus
```

### setComfyUI(body)

Connect a ComfyUI, change its token, or disconnect it (Admin)

The token is stored in the secrets folder, sent as a Bearer token, and never returned. An empty token keeps the stored one; clear_token removes it; an empty base_url disconnects.

```kotlin
fun setComfyUI(body: SetComfyUIRequest): ComfyUIStatus
```

### setDependencyUpdates(id, body)

Turn automatic updates on or off for one dependency (#1574)

For llama.cpp and reolink-cli, which Toskar updates by itself as it starts and weekly. off keeps the installed version until Update now or automatic again; the dependency_updates setting still turns them all off. Admins only (contract 1.149).

```kotlin
fun setDependencyUpdates(id: String, body: DependencyPatch): Dependency
```

### setExternalServer(body)

Set the external server's base URL and API key

The key is stored in the secrets folder and never returned. An empty api_key keeps the stored one; clear_key removes it; an empty base_url turns the server off.

```kotlin
fun setExternalServer(body: SetExternalServerRequest): ExternalServer
```

### setMemoryLearning(body)

Turn learning from conversations on or off for the person

```kotlin
fun setMemoryLearning(body: SetMemoryLearningRequest): MemoryLearning
```

### setModelAlwaysRunning(id, body)

Keep a model running

Keep a chat model installed on this computer loaded, or let the idle sweep unload it again. Turning it on loads it. It loads when Toskar starts and again if it stops, and is not unloaded when idle (#966, contract 1.94). On a graphics card with memory of its own it steps aside while a picture or clip is made, and loads again two minutes after the last one ends (#1566).

```kotlin
fun setModelAlwaysRunning(id: String, body: SetModelAlwaysRunningRequest): ModelAlwaysRunning
```

### setModelContext(id, body)

Set a model's context window

The context window a chat model installed on this computer starts with: 0 for Auto (the largest of 8K, 16K, or 32K at which it is still an excellent fit), or one of its context_options. A loaded model starts again with it on its next request (#962, contract 1.69).

```kotlin
fun setModelContext(id: String, body: SetModelContextRequest): ModelContext
```

### setModelProjector(id, body)

Give an added model its vision projector

A GGUF vision projector (mmproj) on this computer, copied beside the model so it can see pictures (#467).

```kotlin
fun setModelProjector(id: String, body: SetModelProjectorRequest): ModelVision
```

### setModelSlots(id, body)

Set how many requests a model answers at once

How many requests a chat model installed on this computer answers at once, 1 to 4, so a swarm can run that many agents on it together. llama-server starts with --parallel set to it, and each slot keeps the whole context window, so the model takes more memory. A loaded model starts again with it on its next request (#1135, contract 1.88).

```kotlin
fun setModelSlots(id: String, body: SetModelSlotsRequest): ModelSlots
```

### setModelSpeculation(id, body)

Turn guessing ahead Auto or Off for a model

Speculative decoding for a chat model installed on this computer: auto (on where this llama-server has it) or off. A loaded model changes when it next starts (#835, contract 1.67).

```kotlin
fun setModelSpeculation(id: String, body: SetModelSpeculationRequest): ModelSpeculation
```

### setMyPreferences(body)

Save your own languages (#206)

The request's person's App language, assistant language, model suggestions, thinking sound, and notices for their finished automations, whatever their role. The Owner's are the install's, which others start from until they choose. Answers with the person's settings.

```kotlin
fun setMyPreferences(body: SetMyPreferencesRequest): JsonObject
```

### setNothingLeaves(body)

Turn "Nothing leaves this computer" on or off, and set the addresses still allowed (#232, contract 1.189)

While it's on, Toskar connects to no other computer but the allowed ones: names, IP addresses, and ranges such as 192.168.1.0/24. What was refused fails with NOTHING_LEAVES. GET /api/v1/privacy returns it as nothing_leaves, and GET /api/v1/settings whether it's on.

```kotlin
fun setNothingLeaves(body: SetNothingLeavesRequest): Unit
```

### setOwnAvatar(body)

Keep your own voice chat avatar

An SVG of at most 200 KB. Toskar keeps shapes, paths, gradients, clipping and embedded PNG, JPEG or WebP pictures, and leaves out everything else, such as scripts, fonts and links to other sites. It then shows the picture in voice chat. Refused with INVALID_AVATAR when it isn't usable SVG, and with AVATAR_UPLOADS_OFF when an Admin turned uploads off for Members.

```kotlin
fun setOwnAvatar(body: String): OwnAvatarSaved
```

### setOwnThinkingSound(body)

Keep your own thinking sound

A 16-bit PCM WAV recording, at most 8 MB. Toskar trims the silence around it, keeps at most 1.5 seconds, fades it in and out, and makes it as soft as the bubbles. A silent or unreadable file is refused with INVALID_SOUND.

```kotlin
fun setOwnThinkingSound(body: ByteArray): Unit
```

### setPersonalization(body)

Save how the person likes answers. Style only; it cannot grant a permission.

```kotlin
fun setPersonalization(body: PersonalStyle? = null): Unit
```

### setPersonCapabilities(id, body)

Allow or Block something for one person (#589)

true allows, false blocks, and null is as their role's. The Owner's are fixed.

```kotlin
fun setPersonCapabilities(id: String, body: Map<String, Boolean?>): PersonCapabilities
```

### setPersonProfiles(id, body)

Pin a Member or Visitor to profiles (#345)

profiles: a list replaces their role's pin, [] is any profile, and null is their role's again. The Owner and Admins can't be pinned.

```kotlin
fun setPersonProfiles(id: String, body: SetPersonProfilesRequest): Person
```

### setPluginRules(body)

Turn plugins off, or allow only listed ones (#587, contract 1.215)

Installed plugins the rules don't allow stop at once and stay installed. Admin.

```kotlin
fun setPluginRules(body: SetPluginRulesRequest): PluginRules
```

### setPrivatePassphrase(body)

Lock your private items with a passphrase, or change it (#453)

```kotlin
fun setPrivatePassphrase(body: SetPrivatePassphraseRequest): PrivateRecovery
```

### setQuietHours(body)

Set quiet hours

```kotlin
fun setQuietHours(body: QuietHours): QuietHours
```

### setRoleCapabilities(role, body)

Change what a role may use (#589)

Only the Owner changes the Admins'. The Owner's are fixed.

```kotlin
fun setRoleCapabilities(role: String, body: Map<String, Boolean>): Map<String
```

### setRoleProfiles(role, body)

Pin a role to profiles (#345)

```kotlin
fun setRoleProfiles(role: String, body: SetRoleProfilesRequest): ProfilePins
```

### setRunRetention(body)

Set how long run records are kept; 0 keeps them

```kotlin
fun setRunRetention(body: SetRunRetentionRequest? = null): Unit
```

### setSpeechVoice(language, body)

Choose the voice a language is read aloud in (#1304)

Used by live voice mode, POST /api/v1/speech/say, and the doorbell. An empty voice goes back to automatic: Kokoro where it speaks the language, then Kitten when it's installed, then Piper. Admins only (contract 1.112).

Parameters:

- `language`: A language code, such as de

```kotlin
fun setSpeechVoice(language: String, body: SetSpeechVoiceRequest): VoiceSettings
```

### setTestPrompts(id, body)

Set the prompts evaluation compares

Parameters:

- `id`: Specialized AI id

```kotlin
fun setTestPrompts(id: String, body: SetTestPromptsRequest): List<EvalPrompt>
```

### setToolAccess(body)

Set who gets one source's tools (Admin)

who is everyone (removes the rule), admins, or chosen (Admins and the people and profiles listed).

```kotlin
fun setToolAccess(body: ToolAccessInput): ToolAccessList
```

### setToolEnabled(id, body)

Turn a tool on or off

```kotlin
fun setToolEnabled(id: String, body: SetToolEnabledRequest): ToolEnabled
```

### setUpFeature(id)

Set up everything a feature still needs (#1355)

Starts installing every missing need that this computer, or a paired one, can install: models, the voice, and picture or clip models. It returns at once; GET /api/v1/features shows how it's going. Admins only (contract 1.119).

```kotlin
fun setUpFeature(id: String): Feature
```

### shareBenchmark(id, body)

Share a finished benchmark's speeds with the community

Sends exactly what the preview says and a random rating ID to the ratings service, and answers as the preview does. Sharing the same model and setup again replaces what was shared. The share_benchmarks setting does this for every benchmark that finishes. Admins only (contract 1.194, #964).

```kotlin
fun shareBenchmark(id: String, body: ShareBenchmarkRequest? = null): List<BenchmarkShare>
```

### shareChat(id, body)

Share a chat as a read-only page on the network, or get the link it has (#1585)

Members and Visitors need the share_chats capability, off until an Admin allows it.

```kotlin
fun shareChat(id: String, body: ShareChatRequest? = null): ChatShare
```

### shareProject(id, body)

Share a project

Replaces who the project is shared with, for `view` or `chat`. Everyone in it reads all its chats. The chats of someone left out move out of it and stay theirs.

```kotlin
fun shareProject(id: String, body: ShareProjectRequest): Project
```

### showMessageVersion(id, mid)

Show a version of its point in the chat, with what followed it (#447)

```kotlin
fun showMessageVersion(id: String, mid: String): List<Message>
```

### signIn(body)

Sign in with a username and password (#206)

Sets the session cookie. Five failures for a username in 15 minutes, or twenty from an address in ten, answer 429 SIGN_IN_THROTTLED for a while.

```kotlin
fun signIn(body: SignInRequest): Principal
```

### signInMCPServer(id, body)

Start signing in to the tool source's service; returns the address to open

```kotlin
fun signInMCPServer(id: String, body: SignInMCPServerRequest? = null): Unit
```

### signOut()

Sign out this browser

```kotlin
fun signOut(): Unit
```

### signOutMCPServer(id)

Forget the tool source's sign-in

```kotlin
fun signOutMCPServer(id: String): Unit
```

### speechSay(body)

Read a little text aloud in the computer's voice (#795)

Answers a WAV file (16-bit PCM, mono, 24 kHz) of the text, read in live voice mode's voice: Kokoro where it speaks the language (English, Spanish, French, Italian, Portuguese), Piper elsewhere. Nothing is kept. Meant for a client that speaks an answer as it arrives, a sentence or a few at a time (at most 1000 characters). voice is a Kokoro voice such as af_heart or a Piper voice; empty is the language's own. language is the text's, such as en or pt-BR; empty detects it. Visitors and paired devices may use it, with the voice capability (contract 1.101).

```kotlin
fun speechSay(body: SpeechSayRequest): ByteArray
```

### speechVoices()

The Voice settings (#1304)

Kitten TTS 2 mini's install, and each language read-aloud speaks with the voices it can be read in and the one chosen. Admins only (contract 1.112).

```kotlin
fun speechVoices(): VoiceSettings
```

### startBenchmark(body)

Start a multi-model benchmark

```kotlin
fun startBenchmark(body: BenchmarkRequest): BenchmarkJob
```

### startDevicePairing(body)

Show a 6-digit code a phone connects with, replacing any other

```kotlin
fun startDevicePairing(body: StartDevicePairingRequest? = null): DevicePairing
```

### startImageSetup(body)

Install stable-diffusion.cpp and an image model in the background

```kotlin
fun startImageSetup(body: StartImageSetupRequest): ImageSetup
```

### startImportSuggestions()

Look through the person's imported chats with the main model for things to remember; nothing is saved (#1578)

```kotlin
fun startImportSuggestions(): MemorySuggestions
```

### startModel(id, body)

Load a model

```kotlin
fun startModel(id: String, body: StartModelRequest? = null): RunningModelView
```

### startMove(body)

Move a paired computer's Toskar here (Admin)

Asks the paired computer, where an Admin has to allow it. This one then copies its models and data, and starts again as that computer's Toskar. What was here goes to a pre-restore folder. The other one sets its data aside and starts fresh. GET /move shows how far it is. While its data is handed over, the other one refuses every change with 503 MOVING (contract 1.176,

```kotlin
fun startMove(body: MoveInput): MoveStatus
```

### startOIDC()

Go to the provider to sign in (#206)

Redirects to the provider with PKCE, and sets a short-lived cookie with the sign-in's state. return is the path in Toskar to go to afterwards.

```kotlin
fun startOIDC(`return`: String? = null): Unit
```

### startPrivateOver()

Delete all your private items and their key, for a lost passphrase (#453)

```kotlin
fun startPrivateOver(): PrivateStatus
```

### startSubscriptionCheckout()

Subscribe to access from anywhere here, with Stripe (#639)

Body {plan}: monthly or yearly. Opens a Stripe checkout at yeix.io, which bills for Toskar, for this computer's route on Toskar's relay, and answers {url}, its page, for the person to open. Toskar then asks the relay every few seconds whether it's paid; once it is, it keeps the relay token, turns access from anywhere on, and renews the token as the subscription does. Admins only. 400 SUBSCRIPTION_PLAN_INVALID; 409 SUBSCRIPTION_IN_APP_ONLY in the Mac App Store's copy, SUBSCRIPTION_OWN_RELAY with an organization's relay, SUBSCRIPTION_ACTIVE when this computer already has a current token; 503 RELAY_SOLD_OUT when Toskar's relay takes no new subscriptions; 502 BILLING_UNAVAILABLE.

```kotlin
fun startSubscriptionCheckout(): Unit
```

### startSwarm(body)

Start a swarm

Runs prompt as a swarm turn in conversation_id, or a new chat, in the background (contract 1.88, #1135). Returns the swarm at once; its agents fill in when the coordinator has planned them, and swarm.* events on /events follow it. A chat with no project gets one named after the job. Questions only for now: a task in a folder runs as one. Needs the member role.

```kotlin
fun startSwarm(body: StartSwarmRequest): Swarm
```

### startTraining(id, body)

Start training

Parameters:

- `id`: Specialized AI id

```kotlin
fun startTraining(id: String, body: StartTrainingRequest? = null): TrainingJob
```

### startVideoSetup(body)

Install stable-diffusion.cpp and a video model in the background

```kotlin
fun startVideoSetup(body: StartVideoSetupRequest): ImageSetup
```

### startWebAPISignIn(id)

Start signing in to a web API that uses OAuth's authorization code grant (#1593); Admin

```kotlin
fun startWebAPISignIn(id: String): WebAPISignIn
```

### stopChat(body)

Stop a conversation's running turn

```kotlin
fun stopChat(body: StopChatRequest): ChatStopped
```

### stopModel(id, body)

Unload a model instance

```kotlin
fun stopModel(id: String, body: StopModelRequest? = null): OK
```

### stopMove()

Stop a move to this computer, or take back the permission for one from it (Admin)

```kotlin
fun stopMove(): MoveStatus
```

### stopSharingChat(id)

Switch a chat's share link off

```kotlin
fun stopSharingChat(id: String): Unit
```

### stopSwarm(id)

Stop a swarm

Stops every agent and the coordinator's turn. What they wrote stays in their chats. To stop one agent, stop its chat with POST /api/v1/chat/stop; the others go on.

```kotlin
fun stopSwarm(id: String): ChatStopped
```

### takeBackMove()

Use this computer again after its Toskar moved (Admin)

Puts the data that was set aside back and starts again with it. The computer it moved to keeps its copy.

```kotlin
fun takeBackMove(): MoveStatus
```

### takeOverChatBrowser(id)

Take over the page

Toskar finishes the step it is on, then waits until the page is handed back (contract 1.177).

```kotlin
fun takeOverChatBrowser(id: String): BrowserView
```

### testNotificationDestination(id)

Send a test notification now

```kotlin
fun testNotificationDestination(id: String): OK
```

### testTool(id, body)

Run a tool once with the given arguments

```kotlin
fun testTool(id: String, body: TestToolRequest): JsonObject
```

### toolActivity()

Recent tool calls and pending approvals

```kotlin
fun toolActivity(): List<ToolActivity>
```

### toolProviders()

Each computer's providers for tools that can run on any paired computer, and their state

```kotlin
fun toolProviders(): List<NodeToolProviders>
```

### trainingBackends()

Trainers on this computer and whether each can run

```kotlin
fun trainingBackends(): List<TrainingBackend>
```

### trainingBaseModels(goal)

Trainable base models, ranked for a goal

```kotlin
fun trainingBaseModels(goal: String? = null): List<TrainingBaseModel>
```

### trainingPlan(id)

Training plan: fit, downloads, disk, time, and the computer to train on

Parameters:

- `id`: Specialized AI id

```kotlin
fun trainingPlan(id: String): TrainingPlan
```

### trainingSamples()

Sample material files

```kotlin
fun trainingSamples(): List<TrainingSample>
```

### transcribeRecording(body)

A recording's text, for speaking a message instead of typing it (yeixio/toskar-apps#155)

The recording is attached first with POST /api/v1/artifacts (audio). Runs speech.transcribe (Whisper) on this computer or a paired one that has it, and answers the text for the person to check before sending. Visitors and paired devices may use it.

```kotlin
fun transcribeRecording(body: TranscribeRecordingRequest): Transcription
```

### tryTopics(id, body)

Try one message against a profile's topic controls (#345)

message (up to 2000 characters), and optional topics: draft topic controls used in place of the saved ones. Nothing is saved. The answer is a quick one, without tools, knowledge, or memories.

```kotlin
fun tryTopics(id: String, body: TryTopicsRequest): Unit
```

### undeployAI(id)

Stop serving a specialized AI

Parameters:

- `id`: Specialized AI id

```kotlin
fun undeployAI(id: String): SpecializedAI
```

### undoMemoryChange(id)

Undo one learned change

```kotlin
fun undoMemoryChange(id: String): Unit
```

### unlockPrivate(body)

Unlock your private items with the passphrase or the recovery code (#453)

```kotlin
fun unlockPrivate(body: UnlockPrivateRequest): PrivateStatus
```

### unregisterPush()

Stop pushes to this device

```kotlin
fun unregisterPush(): Unit
```

### updateAddedModel(id, body)

Rename or retag an added model

For a model added from a file or a link; catalog models keep their own (#467). Tags are general, coding, reasoning, and writing; vision comes with a projector.

```kotlin
fun updateAddedModel(id: String, body: UpdateAddedModelRequest): AddedModel
```

### updateAI(id, body)

Update a specialized AI

Parameters:

- `id`: Specialized AI id

```kotlin
fun updateAI(id: String, body: UpdateAIRequest): SpecializedAI
```

### updateAutomation(id, body)

Change only the fields given

```kotlin
fun updateAutomation(id: String, body: AutomationInput): Automation
```

### updateConversation(id, body)

Update conversation

```kotlin
fun updateConversation(id: String, body: UpdateConversationRequest? = null): Conversation
```

### updateDependency(id)

Update one dependency now (#1564)

Starts installing a newer release of llama.cpp, or the reolink-cli this Toskar was built with, and returns at once with the dependency in state updating; GET /api/v1/dependencies shows how it went. Admins only (contract 1.144).

```kotlin
fun updateDependency(id: String): Dependency
```

### updateExample(id, eid, body)

Edit or exclude an example

Parameters:

- `id`: Specialized AI id

```kotlin
fun updateExample(id: String, eid: String, body: UpdateExampleRequest): Unit
```

### updateKnowledgeSource(id, body)

Rename a source, replace a text source's content, or change its connection

```kotlin
fun updateKnowledgeSource(id: String, body: UpdateKnowledgeSourceRequest): KnowledgeSource
```

### updateMCPServer(id, body)

Change enabled, allow_sampling, always_offer, share_paired, keywords, or per-tool policies (allow, ask, default)

```kotlin
fun updateMCPServer(id: String, body: JsonObject? = null): Unit
```

### updateMemory(id, body)

Edit, turn off, or keep a memory on this computer only

```kotlin
fun updateMemory(id: String, body: UpdateMemoryRequest): Memory
```

### updateNode(id, body)

Change how a paired computer is used

Sets whether Toskar wakes the computer over the network when it sleeps and only it has the model a chat needs (#1362, contract 1.164).

```kotlin
fun updateNode(id: String, body: UpdateNodeRequest): JsonObject
```

### updateNotificationDestination(id, body)

Change a destination; an empty password keeps the stored one

```kotlin
fun updateNotificationDestination(id: String, body: NotificationDestinationInput): NotificationDestination
```

### updatePortal(id, body)

Change a chat portal (#205)

Any of slug, name, profile_id, tools (none, read_only, profile), memory, language, access (open, passcode), passcode (empty removes it), branding (a JSON object), and enabled. Turning it off stops its visitors at once.

```kotlin
fun updatePortal(id: String, body: JsonObject): Portal
```

### updatePrivateItem(id, body)

Replace a private item's contents (#453)

```kotlin
fun updatePrivateItem(id: String, body: PrivateItemInput): PrivateItem
```

### updateProfile(id, body)

Update a profile, including its orchestration controls

```kotlin
fun updateProfile(id: String, body: JsonObject): JsonObject
```

### updateProject(id, body)

Change a project

Fields left out stay as they are. folder needs the admin role and must be a folder on the Toskar computer.

```kotlin
fun updateProject(id: String, body: ProjectInput): Project
```

### updateReolinkCamera(camera, body)

Change a camera beside the connection's; a blank password keeps the stored one (#1476)

```kotlin
fun updateReolinkCamera(camera: String, body: UpdateReolinkCameraRequest): ConnectorStatus
```

### updateSettings(body)

Update settings

```kotlin
fun updateSettings(body: JsonObject): JsonObject
```

### updateSharedListItem(id, item, body)

Reword an item, check it off, or put it back

```kotlin
fun updateSharedListItem(id: String, item: String, body: UpdateSharedListItemRequest): SharedListItem
```

### updateVoicePersona(id, body)

Change a voice persona (#1319)

Admins only (contract 1.129).

```kotlin
fun updateVoicePersona(id: String, body: VoicePersona): VoicePersonas
```

### updateWebAPI(id, body)

Change an added web API (name, address, key, which operations only read)

```kotlin
fun updateWebAPI(id: String, body: WebAPIPatch): WebAPI
```

### uploadArtifact(body)

Upload a file to attach to a chat (up to 25 MB)

```kotlin
fun uploadArtifact(body: UploadArtifactRequest): Artifact
```

### uploadBackup(body)

Send a backup file to restore (Admin)

The body is the .toskarbackup file itself. Returns the path to give POST /backup/restore; the copy is removed once it's restored.

```kotlin
fun uploadBackup(body: ByteArray): UploadedBackup
```

### useComfyWorkflow(name, body)

Use a ComfyUI workflow for new pictures or clips (Admin)

The workflow then makes image.generate's pictures or video.generate's clips in place of the built-in engine, unless a profile chooses otherwise. Another workflow with that use loses it. Empty runs it only by name. The workflow must take a prompt.

```kotlin
fun useComfyWorkflow(name: String, body: UseComfyWorkflowRequest): ComfyWorkflow
```

### useImageBuild(body)

Switch stable-diffusion.cpp to its CPU build, or back to its GPU build

Images and video share the program, so this switches both. The GPU build is Metal on macOS and Vulkan on Linux and Windows, used when a GPU with a Vulkan driver is found; a Vulkan build that can't start on the GPU falls back to the CPU build by itself.

```kotlin
fun useImageBuild(body: UseImageBuildRequest): ImageSetup
```

### useVideoBuild(body)

Switch stable-diffusion.cpp to its CPU build, or back to its GPU build

Images and video share the program, so this switches both. The GPU build is Metal on macOS and Vulkan on Linux and Windows, used when a GPU with a Vulkan driver is found; a Vulkan build that can't start on the GPU falls back to the CPU build by itself.

```kotlin
fun useVideoBuild(body: UseVideoBuildRequest): ImageSetup
```

### voicePersonas()

The voice personas, and the one you picked (#1319)

Voices an Admin made from this computer's voices, each with a name, a language and a speed. A persona reads its own language in its voice and every language at its speed, in voice mode, POST /api/v1/speech/say, and at the door for an automation of yours. reads is false when its voice can't read here now, such as a Kitten voice after Kitten was removed; reads_with is then the voice that reads instead (contract 1.129).

```kotlin
fun voicePersonas(): VoicePersonas
```

### voiceRealtime(mouthShapes)

Live voice mode, over a WebSocket (#795)

Upgrades to a WebSocket that speaks a subset of OpenAI's Realtime protocol, one JSON event per text message (docs/voice.md; subprotocol realtime). Audio is pcm16, mono, 24 kHz, base64 in input_audio_buffer.append and response.audio.delta. The server finds the end of each turn (server_vad), transcribes it with Whisper, answers it in a chat of the caller's, and speaks the answer with Piper a sentence at a time; talking over an answer stops it. response.done's metadata.toskar_latency has stt_ms, llm_first_token_ms, first_audio_ms, and end_to_end_ms. With mouth_shapes=1 in the query, or mouth_shapes true in session.update, each response.audio.delta has mouth, the shapes a voice avatar's mouth takes through its audio (contract 1.198). Visitors and paired devices may use it, with the voice capability (contract 1.100). 426 WEBSOCKET_REQUIRED without an upgrade; 503 SPEECH_UNAVAILABLE when speech isn't set up.

Parameters:

- `mouthShapes`: 1 adds mouth to each response.audio.delta: [{at_ms, shape}], where shape is closed, open, wide, round or teeth (contract 1.198)

```kotlin
fun voiceRealtime(mouthShapes: String? = null): Unit
```

### wakeNode(id)

Wake a sleeping paired computer

Sends a Wake-on-LAN packet for up to 90 seconds, until the computer answers; listNodes says when it's online. Admins may wake any computer, others one with wake_when_needed (#1362, contract 1.164).

```kotlin
fun wakeNode(id: String): Unit
```

### warmModel(body)

Start loading the model a chat would use

Starts loading, in the background, the model a chat on the profile would use, and answers at once (#498), so it loads while someone types or speaks. Never loads beside a model that is answering, nor one that wouldn't fit beside those already loaded.

```kotlin
fun warmModel(body: WarmModelRequest? = null): ModelWarmResponse
```

### webAPISignInCallback(state, code, error)

Where the provider sends the Admin's browser back after signing in to a web API (#1593); Admin. Redirects to Tools.

```kotlin
fun webAPISignInCallback(state: String? = null, code: String? = null, error: String? = null): Unit
```

### withdrawSharedBenchmarks(model)

Take back every shared benchmark of a model

The ratings service deletes them (contract 1.194). Admins only.

```kotlin
fun withdrawSharedBenchmarks(model: String): Unit
```
