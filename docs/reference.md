# docassemble block schema — reference

*Generated from `dist/docassemble-block.schema.json` by `tools/gen_docs.py` — do not edit by hand.*

Each YAML document (block) in an interview file is validated against this schema. The tables below list every recognized top-level key, then the shared definitions they refer to.

## Content kinds

A JSON Schema `string` says nothing about what the text *means*, so every string value in this schema carries a content kind (the `x-da-kind` annotation on its definition) saying how docassemble processes it:

| Kind | Meaning |
|---|---|
| `markdown-mako` | Rendered as Markdown; Mako is executed (`${ … }`, `% if …`) |
| `mako-text` | Inline text; Mako is executed, no block-level Markdown |
| `plain-text` | Literal text — nothing is executed or rendered |
| `python-code` | Python statements, executed by the interview |
| `python-expression` | A single Python expression, evaluated |
| `variable-name` | The name of an interview variable |
| `identifier` | An internal name (block id, analytics id, section keyword, …) |
| `action-name` | The name of an action/event to invoke |
| `module-name` | A Python module (dotted) name |
| `class-name` | A Python class name |
| `file-path` | A file in the package, `package:path`, or URL |
| `url` | A URL; Mako is executed |
| `html` | Raw HTML inserted into the page |
| `javascript` | JavaScript source executed in the browser |
| `css-classes` | Space-separated CSS class name(s) |
| `icon-name` | A decoration / Font Awesome icon name |
| `bootstrap-color` | A Bootstrap color keyword |
| `mime-type` | A MIME content type |
| `language-code` | An ISO-639 language code |
| `keyword` | One of a fixed set of enum values |

## Top-level keys

| Key | Type | Content kind | Description |
|---|---|---|---|
| `question` | [markdownText](#markdowntext) | markdown-mako | The main text of the question posed to the user. |
| `subquestion` | [markdownText](#markdowntext) | markdown-mako | Explanatory text shown below the question. |
| `pre` | [screenPartText](#screenparttext) | — | Text shown above the question. |
| `post` | [screenPartText](#screenparttext) | — | Text shown after the question area. |
| `under` | [screenPartText](#screenparttext) | — | Text shown under the buttons. |
| `right` | [screenPartText](#screenparttext) | — | Text shown to the right of the question (below it on small screens). |
| `submit` | [screenPartText](#screenparttext) | — | Text replacing the standard button area. |
| `help` | [helpSpec](#helpspec) | — | Contents of the Help tab for this question. |
| `audio` | [filePathList](#filepathlist) | — | Audio file(s) played with the question. |
| `video` | [filePathList](#filepathlist) | — | Video file(s) or YouTube/Vimeo references shown with the question. |
| `decoration` | [iconName](#iconname) | icon-name | Icon shown next to the question text. |
| `yesno` | [variableName](#variablename) | variable-name | Variable set to True/False by Yes/No buttons. |
| `noyes` | [variableName](#variablename) | variable-name | Variable set to False/True by Yes/No buttons (inverted). |
| `yesnomaybe` | [variableName](#variablename) | variable-name | Variable set by Yes/No/Don't know buttons. |
| `noyesmaybe` | [variableName](#variablename) | variable-name | Variable set by Yes/No/Don't know buttons (inverted). |
| `field` | [variableName](#variablename) | variable-name | Variable set by this question. Used alone for a continue screen, or together with `choices`/`buttons`/`dropdown`/`combobox` for multiple choice. |
| `fields` | [fieldsSpec](#fieldsspec) | — | List of labeled inputs shown on the screen. |
| `buttons` | [questionChoices](#questionchoices) | — | Multiple-choice options presented as buttons (used with `field` or `event`). |
| `choices` | [questionChoices](#questionchoices) | — | Multiple-choice options presented as radio buttons (used with `field`). |
| `dropdown` | [questionChoices](#questionchoices) | — | Multiple-choice options presented as a dropdown (used with `field`). |
| `combobox` | [questionChoices](#questionchoices) | — | Multiple-choice options presented as a combobox (used with `field`). |
| `signature` | [variableName](#variablename) | variable-name | Variable that stores the user's signature as an image. |
| `continue button field` | [variableName](#variablename) | variable-name | Variable set to True when the user presses Continue. |
| `review` | [reviewSpec](#reviewspec) | — | Items shown on an answer-review screen. |
| `event` | [variableNameList](#variablenamelist) | — | Variable/event name this screen handles (e.g. an ending screen or an action target). The screen is shown when interview logic seeks this name. |
| `datatype` | [datatype](#datatype) | keyword | Datatype applied when using `field` without `fields` (e.g. with `min`/`max`). |
| `validation code` | [pythonCode](#pythoncode) | python-code | Python code that validates the whole screen's input (raise a validation error to reject). |
| `allow emailing` | [booleanOrExpression](#booleanorexpression) | python-expression | Whether the attachment screen offers emailing the documents. |
| `allow downloading` | [booleanOrExpression](#booleanorexpression) | python-expression | Whether the attachment screen offers a Download All button. |
| `always include editable files` | [booleanOrExpression](#booleanorexpression) | python-expression | Include editable formats in the "Download All" zip. |
| `zip filename` | [makoText](#makotext) | mako-text | Name of the zip file offered on attachment screens. |
| `include attachment notice` | [booleanOrExpression](#booleanorexpression) | python-expression | Show the standard notice above attachments. |
| `describe file types` | [booleanOrExpression](#booleanorexpression) | python-expression | Describe file formats on the attachment screen. |
| `manual attachment list` | [booleanOrExpression](#booleanorexpression) | python-expression | Suppress the automatic attachment list on the screen. |
| `attachment` | [attachmentsSpec](#attachmentsspec) | — | Document(s) assembled and offered on this screen. |
| `attachments` | [attachmentsSpec](#attachmentsspec) | — | Document(s) assembled and offered on this screen. |
| `attachment code` | [pythonExpression](#pythonexpression) | python-expression | Python expression producing the list of attachments. |
| `code` | [pythonCode](#pythoncode) | python-code | Python code that computes variables when they are needed. |
| `mandatory` | [booleanOrExpression](#booleanorexpression) | python-expression | Marks the block as mandatory: it runs/displays when reached in file order. True/False or a Python expression. |
| `initial` | [booleanOrExpression](#booleanorexpression) | python-expression | Run this code block every time the screen loads. |
| `reconsider` | boolean or [variableNameList](#variablenamelist) | — | On a code block: True to re-run rather than use cached values. On a question: list of variables to recompute when the question is shown. |
| `need` | [variableNameList](#variablenamelist) | — | Variables that must be defined before this block runs. |
| `depends on` | [variableNameList](#variablenamelist) | — | Variables whose change invalidates this block's result. |
| `undefine` | [variableNameList](#variablenamelist) | — | Variables to undefine when this question is shown. |
| `sets` | [variableNameList](#variablenamelist) | — | Variable(s) this block should be understood to define. |
| `only sets` | [variableNameList](#variablenamelist) | — | Like `sets`, but also disables automatic variable scanning. |
| `scan for variables` | boolean | — | Set False to stop docassemble from auto-detecting which variables the block sets. |
| `allowed to set` | [variableNameList](#variablenamelist) or object | — | Variables this question is allowed to set (when restrict input variables is enabled). |
| `metadata` | [metadataBlock](#metadatablock) | — | Information about the interview (title, authors, UI configuration). |
| `objects` | [objectsSpec](#objectsspec) | — | Object variables to instantiate (list of `variable: ClassName`). |
| `objects from file` | array | — | Objects imported from a YAML/JSON data file (list of `variable: filename`). |
| `include` | array | — | Other interview YAML files whose blocks are incorporated. |
| `imports` | array | — | Python modules imported with `import` into the interview namespace. |
| `modules` | array | — | Python modules imported with `from … import *`. |
| `features` | [featuresBlock](#featuresblock) | — | Interview-wide feature toggles (progress bar, navigation, CSS/JS, …). |
| `sections` | [sectionsSpec](#sectionsspec) | — | Sections used by the navigation bar. |
| `interview help` | [interviewHelpBlock](#interviewhelpblock) | — | Help content added to every screen's Help tab. |
| `def` | [identifier](#identifier) | identifier | Name of a Mako `<%def>` collection defined by this block (used with `mako`). |
| `mako` | [makoText](#makotext) | mako-text | Mako `<%def>` source made available to templates (used with `def`). The value is Mako template source code. |
| `default screen parts` | [defaultScreenParts](#defaultscreenparts) | — | Default content for screen regions across the interview. |
| `default validation messages` | object | — | Interview-wide overrides for input validation error messages. |
| `default language` | [languageCode](#languagecode) or null | language-code | Language assumed for subsequent blocks in this file (or `null` to reset). |
| `translations` | [translationsSpec](#translationsspec) | — | Translation files providing translated interview text. |
| `machine learning storage` | [filePath](#filepath) | file-path | File that stores machine-learning training data for this interview. |
| `image sets` | [imageSets](#imagesets) | — | Named sets of decoration icons with attribution. |
| `images` | object | — | Decoration icons (name → file), without attribution. |
| `terms` | [termsSpec](#termsspec) | — | Vocabulary terms shown as tooltips when marked with curly braces. |
| `auto terms` | [termsSpec](#termsspec) | — | Vocabulary terms highlighted automatically wherever they appear. |
| `order` | array | — | Precedence order of blocks (list of block `id`s). |
| `default role` | [stringOrStringList](#stringorstringlist) | — | Default user role(s) for multi-user interviews (used with `code`). |
| `role` | [stringOrStringList](#stringorstringlist) | — | Role(s) allowed to see this question in a multi-user interview. |
| `on change` | [onChangeSpec](#onchangespec) | — | Code to run when specific variables change (variable → code). |
| `reset` | array | — | Variables undefined at every screen load. |
| `template` | [variableName](#variablename) | variable-name | Variable name holding a reusable text template (used with `subject`/`content`/`content file`). |
| `subject` | [markdownText](#markdowntext) | markdown-mako | Subject line of a template. |
| `content` | [markdownText](#markdowntext) | markdown-mako | Body of a template (Markdown/Mako). |
| `content file` | [filePathList](#filepathlist) or object | — | File containing the template body. |
| `table` | [variableName](#variablename) | variable-name | Variable name holding a table rendering of a list/dict (used with `rows`/`columns`). |
| `rows` | [pythonExpression](#pythonexpression) | python-expression | Python expression for the DAList/DADict the table iterates over. |
| `columns` | [tableColumns](#tablecolumns) | — | Table columns (list of `Header: expression`). |
| `allow reordering` | [booleanOrExpression](#booleanorexpression) | python-expression | Let the user reorder table rows. |
| `edit` | array or boolean | — | Fields editable from the table, or False to disable editing. |
| `delete buttons` | boolean | — | Show delete buttons in the table's edit column. |
| `confirm` | boolean | — | Ask for confirmation before deleting a row. |
| `read only` | boolean or [variableName](#variablename) | variable-name | Whether rows can be edited/deleted: a boolean, or the name of a row-item attribute that decides it. |
| `require gathered` | boolean | — | Set False to show the table even while the list is still being gathered. |
| `show incomplete` | boolean | — | Show rows whose items are incomplete. |
| `not available label` | [makoText](#makotext) | mako-text | Text used for cells whose value is not available. |
| `show if empty` | boolean or [markdownText](#markdowntext) | markdown-mako | Whether to show the table when it has no rows (boolean), or Markdown + Mako text to show instead. |
| `sort key` | [pythonExpression](#pythonexpression) | python-expression | Function used to sort the rows. |
| `sort reverse` | boolean | — | Sort rows in descending order. |
| `filter` | [pythonExpression](#pythonexpression) | python-expression | Expression selecting which rows appear. |
| `variable name` | [variableName](#variablename) | variable-name | Variable that a `data`/`data from code`/`objects from file` block defines. |
| `data` | any | — | Static data stored in the variable named by `variable name`. |
| `data from code` | any | — | Like `data`, but every leaf value is a Python expression. |
| `use objects` | boolean or any | — | Convert lists/dicts into DALists/DADicts (true/false), or the keyword `objects` for full object conversion. |
| `gathered` | boolean | — | Whether lists/dicts created by this block are marked as gathered. |
| `id` | [identifier](#identifier) | identifier | Unique identifier for the block (used by `order`, `supersedes`, analytics, and error messages). |
| `ga id` | [identifier](#identifier) | identifier | Google Analytics identifier for this question. |
| `segment id` | [identifier](#identifier) | identifier | Segment identifier for this question. |
| `segment` | object | — | Segment integration configuration (`id` and `arguments`). |
| `comment` | any | — | Author notes; ignored by docassemble. |
| `css` | [htmlText](#htmltext) | html | Raw HTML (e.g. a `<link>`/`<style>`) added to the page head for this question. |
| `script` | [htmlText](#htmltext) | html | Raw HTML (e.g. a `<script>`) added at the end of the page for this question. |
| `js` | [javascriptText](#javascripttext) | javascript | JavaScript executed when the screen loads. |
| `css class` | [cssClasses](#cssclasses) | css-classes | CSS class applied to the body element of the screen. |
| `table css class` | [cssClasses](#cssclasses) | css-classes | CSS class applied to Markdown-generated tables on the screen. |
| `question metadata` | any | — | Arbitrary metadata about the question, exposed in its JSON representation. |
| `language` | [languageCode](#languagecode) | language-code | Language of this block (two-letter code); the block is used when the interview language matches. |
| `generic object` | [className](#classname) | class-name | Class name for a generic question that uses the special variable `x`. |
| `if` | [pythonExpression](#pythonexpression) or array | python-expression | Python condition(s) under which this question is applicable. |
| `supersedes` | [identifier](#identifier) or array | identifier | Block id(s) that this block takes precedence over. |
| `section` | [identifier](#identifier) | identifier | Navigation section this question belongs to (a keyword from the `sections` block). |
| `progress` | number or null | — | Progress bar percentage when this question is shown (0–100, or None). |
| `breadcrumb` | [makoText](#makotext) | mako-text | Text for this screen in breadcrumb navigation. |
| `reload` | boolean or integer | — | Reload the screen periodically (True, or seconds between reloads). |
| `prevent going back` | [booleanOrExpression](#booleanorexpression) | python-expression | Disallow returning to the previous screen. |
| `back button` | [booleanOrExpression](#booleanorexpression) | python-expression | Show a back button at the bottom of this screen. |
| `back button label` | [makoText](#makotext) | mako-text | Custom text for the bottom back button. |
| `corner back button label` | [makoText](#makotext) | mako-text | Custom text for the upper-left back button. |
| `continue button label` | [makoText](#makotext) | mako-text | Custom text for the Continue button. |
| `continue button color` | [bootstrapColor](#bootstrapcolor) | bootstrap-color | Color of the Continue button. |
| `hide continue button` | [booleanOrExpression](#booleanorexpression) | python-expression | Hide the Continue button when the expression is true. |
| `disable continue button` | [booleanOrExpression](#booleanorexpression) | python-expression | Disable the Continue button when the expression is true. |
| `resume button label` | [makoText](#makotext) | mako-text | Custom text for the Resume button. |
| `action buttons` | [actionButtons](#actionbuttons) | — | Extra buttons that trigger actions or open URLs. |
| `usedefs` | [identifier](#identifier) or array | identifier | Name(s) of Mako `def` blocks made available in this block's templates. |
| `response` | [makoText](#makotext) | mako-text | Raw text returned to the browser instead of a screen (for APIs). Mako is executed. |
| `binaryresponse` | [pythonExpression](#pythonexpression) | python-expression | Binary content returned to the browser instead of a screen (usually a Python expression producing bytes). |
| `response filename` | [plainText](#plaintext) | plain-text | Filename suggested for a `response` download. |
| `content type` | [mimeType](#mimetype) | mime-type | MIME type of a `response`. |
| `redirect url` | [urlText](#urltext) | url | URL the browser is redirected to instead of showing a screen. |
| `null response` | [booleanOrExpression](#booleanorexpression) | python-expression | Return an empty response (used with `event` handlers). |
| `all_variables` | [booleanOrExpression](#booleanorexpression) | python-expression | Return all interview variables as JSON (used with `response`-style blocks). |
| `include_internal` | boolean | — | Include internal variables in an `all_variables` response. |

## Shared definitions

### attachmentSpec

Describes one document to assemble. Provide document content via exactly one of `content`, `content file`, `docx template file`, or `pdf template file`.

| Key | Type | Description |
|---|---|---|
| `name` | [makoText](#makotext) | Display name of the document. |
| `filename` | [makoText](#makotext) | Base filename (without extension) used for downloads. |
| `description` | [markdownText](#markdowntext) | User-facing description shown with the document. |
| `variable name` | [variableName](#variablename) | Variable in which to store the assembled document (a DAFileCollection). |
| `content` | [markdownText](#markdowntext) | Content of the document (Markdown + Mako). |
| `content file` | [filePathList](#filepathlist) or object | Markdown template file(s) to use as content, or a dictionary with `code` (a Python expression producing the file reference). |
| `docx template file` | [filePathList](#filepathlist) or object | DOCX template (Jinja2 syntax) to fill, or a dictionary with `code` (a Python expression producing the file reference). |
| `pdf template file` | [filePathList](#filepathlist) or object | Fillable PDF form to fill, or a dictionary with `code` (a Python expression producing the file reference). |
| `fields` | object or array | For PDF templates — mapping of form field names to values (list of single-entry dicts, or one dict). Values are Mako text. |
| `field variables` | array | Interview variables passed through to the template by name. |
| `raw field variables` | array | Variables passed to a DOCX template without conversion to text. |
| `field code` | array or object | Python expressions evaluated to supply template values (list of `field name: expression` dicts, or one dict). |
| `code` | [pythonExpression](#pythonexpression) | Python expression returning a dictionary of field values. |
| `valid formats` | array | Output formats offered to the user. |
| `pdf/a` | [booleanOrExpression](#booleanorexpression) | Produce an archival PDF/A file. |
| `tagged pdf` | [booleanOrExpression](#booleanorexpression) | Produce a tagged (accessible) PDF. |
| `editable` | [booleanOrExpression](#booleanorexpression) | Leave PDF form fields editable after filling. |
| `pdftk` | boolean | Use pdftk instead of the default library to fill PDF fields. |
| `rendering font` | [filePath](#filepath) | Font file used when flattening text onto a non-editable PDF. |
| `password` | [plainText](#plaintext) | Password protecting the resulting PDF (literal text). |
| `owner password` | [plainText](#plaintext) | Owner password for the resulting PDF (literal text). |
| `persistent` | [booleanOrExpression](#booleanorexpression) | Keep the assembled file after the session is deleted. |
| `private` | [booleanOrExpression](#booleanorexpression) | Restrict access to the assembled file. |
| `allow privileges` | [pythonExpression](#pythonexpression) or array | Privilege levels allowed to access the assembled file: a list of privilege names, or a Python expression producing one. |
| `allow users` | [pythonExpression](#pythonexpression) or array | Users allowed to access the assembled file: a list of user identifiers, or a Python expression producing one. |
| `metadata` | object | Pandoc metadata controlling PDF/RTF appearance (fonts, margins, headers, …). |
| `initial yaml` | [filePathList](#filepathlist) | YAML file(s) providing default Pandoc metadata. |
| `additional yaml` | [filePathList](#filepathlist) | YAML file(s) providing supplementary Pandoc metadata. |
| `template file` | [filePath](#filepath) | Custom LaTeX template used for PDF conversion. |
| `rtf template file` | [filePath](#filepath) | Custom template used for RTF conversion. |
| `docx reference file` | [filePath](#filepath) | Reference DOCX supplying styles for DOCX conversion. |
| `hyperlink style` | [plainText](#plaintext) | Character style applied to hyperlinks in a DOCX template (literal style name). |
| `update references` | [booleanOrExpression](#booleanorexpression) | Update tables of contents / cross-references in the DOCX output. |
| `skip undefined` | [booleanOrExpression](#booleanorexpression) | Leave blanks for undefined variables instead of raising errors. |
| `redact` | [booleanOrExpression](#booleanorexpression) | Apply redaction to the document (used with the `redact()` function). |
| `language` | [languageCode](#languagecode) | Language used when assembling this document. |
| `decimal places` | integer | Decimal precision for numeric values passed to the template. |
| `orientation` | [plainText](#plaintext) | Page orientation for content-based documents (`landscape`). |
| `usedefs` | [identifier](#identifier) or array | Name(s) of Mako `def` blocks made available inside the content. |

### attachmentsSpec

One or more documents to assemble: a single attachment specification or a list of them. (To generate the list with Python, use the `attachment code` key instead.)

Type: [attachmentSpec](#attachmentspec) or array

### markdownText

Content kind: `markdown-mako`

Text shown to the user. Rendered as Markdown, and Mako templating is executed first (`${ variable }`, `% if … / % endif`).

Type: string

### makoText

Content kind: `mako-text`

Short inline text (a label, name, or title) in which Mako templating (`${ variable }`) is executed, but which is not a block of Markdown.

Type: string

### plainText

Content kind: `plain-text`

Literal text. No Mako, Python, or Markdown processing occurs.

Type: string

### pythonCode

Content kind: `python-code`

One or more lines of Python statements executed in the interview's namespace. Usually written as a YAML literal block scalar (`code: |`).

Type: string

### pythonExpression

Content kind: `python-expression`

A single Python expression evaluated in the interview's namespace.

Type: string

### booleanOrExpression

Content kind: `python-expression`

Either a literal true/false, or a string containing a Python expression that is evaluated at runtime to produce the boolean.

Type: boolean or string

### variableName

Content kind: `variable-name`

The name of an interview variable, e.g. `user.name.first` or `favorite_fruit`. Dots and bracket indices are allowed.

Type: string

### variableNameList

Variable name or list of variable names

Type: [variableName](#variablename) or array

### identifier

Content kind: `identifier`

An internal name (such as a block `id` or analytics id). Plain text; nothing is executed.

Type: string

### actionName

Content kind: `action-name`

The name of an action or event to invoke (matched against `event` blocks or url_action targets).

Type: string

### moduleName

Content kind: `module-name`

A Python module name, e.g. `docassemble.base.util` or a relative name like `.custom_functions` for a module in the same package.

Type: string

### className

Content kind: `class-name`

The name of a Python class available in the interview's namespace, e.g. `Individual` or `DAList`.

Type: string

### htmlText

Content kind: `html`

Raw HTML inserted into the page. Not escaped; no Mako is executed.

Type: string

### javascriptText

Content kind: `javascript`

JavaScript source executed in the user's browser.

Type: string

### cssClasses

Content kind: `css-classes`

One or more space-separated CSS class names.

Type: string

### urlText

Content kind: `url`

A URL. Mako templating (`${ … }`) is executed.

Type: string

### iconName

Content kind: `icon-name`

The name of a decoration image (defined in an `images`/`image sets` block) or a Font Awesome icon name.

Type: string

### bootstrapColor

Content kind: `bootstrap-color`

A Bootstrap color keyword such as `primary`, `secondary`, `success`, `danger`, `warning`, `info`, `light`, `dark`, or `link` (custom themes may define others).

Type: string

### mimeType

Content kind: `mime-type`

A MIME content type, e.g. `application/json`.

Type: string

### filePath

Content kind: `file-path`

A file in the current package's `data` folders, or a reference into another package such as `docassemble.demo:data/templates/letter.md`, or a URL.

Type: string

### filePathList

File reference or list of file references

Type: [filePath](#filepath) or array

### languageCode

Content kind: `language-code`

A two-character ISO-639-1 language code, e.g. `en`, `es`, `fr`.

Type: string

### stringOrStringList

Plain text or list of plain text

Type: [plainText](#plaintext) or array

### termsSpec

Vocabulary definitions. Either a dictionary mapping each term to its definition, or a list of single-entry dictionaries (optionally with `phrases` and `definition` keys for multi-phrase terms). Definitions are Markdown + Mako.

Type: object or array

### actionButton

An extra button shown on the screen that runs an action or opens a URL.

| Key | Type | Description |
|---|---|---|
| `label` | [makoText](#makotext) | Text of the button. |
| `action` | [actionName](#actionname) | Name of the action/event to run, or a URL when used with `new window`. |
| `url` | [urlText](#urltext) | URL the button should open (alternative to `action`). |
| `arguments` | object | Dictionary of arguments passed to the action. |
| `color` | [bootstrapColor](#bootstrapcolor) | Color of the button. |
| `icon` | [iconName](#iconname) | Icon shown in the button. |
| `placement` | [plainText](#plaintext) | Where the button appears on the screen. |
| `new window` | boolean or [plainText](#plaintext) | Whether the target opens in a new browser tab/window (boolean, or a literal window target name). |
| `show if` | [pythonExpression](#pythonexpression) | Python expression controlling whether the button is shown. |
| `forget prior` | boolean | If true, the action starts with a fresh action stack. |

### actionButtons

List of extra buttons, or a Python expression (string) that returns such a list.

Type: array or [pythonExpression](#pythonexpression)

### helpSpec

Contents of the Help tab. Either Markdown + Mako text, or a dictionary with `label`, `heading`, `content`, `audio`, and/or `video`.

Type: [markdownText](#markdowntext) or object

### screenPartText

Markdown + Mako text for a screen region (`pre`, `post`, `under`, `right`, `submit`, `footer`, …). A dictionary may be used to provide per-language versions keyed by language code.

Type: [markdownText](#markdowntext) or object

### datatype

Content kind: `keyword`

The type of data the field collects, which controls the input widget shown.

Allowed values: `text`, `area`, `password`, `email`, `raw`, `date`, `time`, `datetime`, `number`, `integer`, `currency`, `range`, `file`, `files`, `camera`, `user`, `environment`, `camcorder`, `microphone`, `yesno`, `noyes`, `yesnowide`, `noyeswide`, `yesnoradio`, `noyesradio`, `yesnomaybe`, `noyesmaybe`, `checkboxes`, `multiselect`, `radio`, `dropdown`, `combobox`, `datalist`, `ajax`, `object`, `object_radio`, `object_checkboxes`, `object_multiselect`, `ml`, `mlarea`

### inputType

Content kind: `keyword`

Overrides how a choice-based or text field is presented, without changing the datatype.

Allowed values: `area`, `dropdown`, `radio`, `combobox`, `datalist`, `ajax`, `hidden`

### fieldCondition

Condition used by `show if` / `hide if` / `enable if` / `disable if`. Either the name of another variable on the screen (the field shows when it is truthy / equals the given value), or a dictionary with `variable` and `is` keys, or a dictionary with `code` containing a Python expression.

Type: [variableName](#variablename) or object

### choiceItem

One selectable option: plain text (label used as the value, Mako executed), a number or boolean, a single-entry dictionary mapping label to value, or a dictionary with explicit keys such as `label`, `value`, `help`, `default`, `image`, `show if`, and `group`.

Type: [makoText](#makotext) or number or boolean or object

### choicesSpec

List of selectable options, or a Python expression (string) evaluated to generate them.

Type: array or [pythonExpression](#pythonexpression)

### fieldItem

One entry in a `fields:` list. The user-visible label is given as a key mapping to the variable name (`Label: variable_name`), or with explicit `label` and `field` keys. All other keys configure the input widget.

| Key | Type | Description |
|---|---|---|
| `label` | [makoText](#makotext) | The label the user sees next to the input. |
| `field` | [variableName](#variablename) | The variable that will be set by this field. |
| `datatype` | [datatype](#datatype) |  |
| `input type` | [inputType](#inputtype) |  |
| `required` | [booleanOrExpression](#booleanorexpression) | Whether the field must be filled in before continuing. |
| `hint` | [makoText](#makotext) | Placeholder text shown inside the input before the user types. |
| `help` | [markdownText](#markdowntext) | Help text shown when the user clicks/hovers the field's help indicator. |
| `default` | any | Pre-filled value for the field. A literal value (not executed), or a dictionary with a `code` key containing a Python expression. |
| `choices` | [choicesSpec](#choicesspec) |  |
| `code` | [pythonExpression](#pythonexpression) | Python expression that generates the list of choices for this field. |
| `exclude` | [pythonExpression](#pythonexpression) | Python expression for choices to exclude from a generated list. |
| `none of the above` | boolean or [makoText](#makotext) | For checkboxes — label text for the "None of the above" option (Mako executed), or false to disable it. |
| `show if` | [fieldCondition](#fieldcondition) | Show this field only when the condition holds. |
| `hide if` | [fieldCondition](#fieldcondition) | Hide this field when the condition holds. |
| `js show if` | [javascriptText](#javascripttext) | JavaScript expression controlling field visibility in the browser. |
| `js hide if` | [javascriptText](#javascripttext) | JavaScript expression that hides the field when true. |
| `enable if` | [fieldCondition](#fieldcondition) | Enable this field only when the condition holds. |
| `disable if` | [fieldCondition](#fieldcondition) | Disable this field when the condition holds. |
| `validate` | [pythonExpression](#pythonexpression) | Python expression naming (or lambda providing) a function that validates the value. |
| `validation messages` | object | Custom error messages keyed by validation type (values are Mako text). |
| `min` | number or [plainText](#plaintext) | Minimum value (number) or earliest date (literal text; not executed). |
| `max` | number or [plainText](#plaintext) | Maximum value (number) or latest date (literal text; not executed). |
| `minlength` | integer | Minimum number of characters (or checkbox selections). |
| `maxlength` | integer | Maximum number of characters (or checkbox selections). |
| `step` | number or [plainText](#plaintext) | Numeric step size / decimal precision for number inputs (number or literal numeric text). |
| `scale` | [plainText](#plaintext) | Scale for `range` sliders (e.g. `logarithmic`). |
| `rows` | integer | Number of rows for an `area` text box. |
| `note` | [markdownText](#markdowntext) | Freestanding Markdown + Mako text displayed in the field list (not an input). |
| `html` | [htmlText](#htmltext) | Raw HTML displayed in the field list (not an input). |
| `no label` | boolean or [variableName](#variablename) | Suppress the label for this field: true/false alongside a `field` key, or — as the documented shorthand — the variable name itself (`- no label: my_variable`). |
| `label above field` | boolean | Place the label above the input instead of beside it. |
| `grid` | integer or object | Bootstrap grid width (1–12) or grid dictionary for laying out fields side by side. |
| `item grid` | integer or object | Grid layout applied to the items of a checkboxes/radio field. |
| `address autocomplete` | boolean or object or [identifier](#identifier) | Enable address autocompletion: true, a configuration dictionary, or the name of a configuration/function (identifier). |
| `accept` | [javascriptText](#javascripttext) | For file fields — accepted MIME types/extensions, written as a JavaScript-style expression string. |
| `maximum image size` | integer or [pythonExpression](#pythonexpression) | For image uploads — maximum width/height in pixels before resizing (integer, or a Python expression). |
| `image upload type` | enum | Format uploaded images are converted to. |
| `file css class` | [cssClasses](#cssclasses) or null | CSS class for the file input widget (null for the browser default). |
| `persistent` | [booleanOrExpression](#booleanorexpression) | For file fields — keep the file after the session is deleted. |
| `private` | [booleanOrExpression](#booleanorexpression) | For file fields — restrict access to the uploading user. |
| `allow users` | [pythonExpression](#pythonexpression) or array | Users allowed to access an uploaded file: a list of user identifiers, or a Python expression producing one. |
| `allow privileges` | [pythonExpression](#pythonexpression) or array | Privilege levels allowed to access an uploaded file: a list of privilege names, or a Python expression producing one. |
| `currency symbol` | [plainText](#plaintext) | Currency symbol overriding the locale default (literal text). |
| `css class` | [cssClasses](#cssclasses) | Extra CSS class(es) applied to the field. |
| `color` | [bootstrapColor](#bootstrapcolor) | Color used by some widgets. |
| `uncheck others` | boolean or array | Make this yes/no checkbox act as "None of the above" (true, or list of fields it unchecks). |
| `check others` | boolean or array | Make this yes/no checkbox act as "All of the above" (true, or list of fields it checks). |
| `object labeler` | [pythonExpression](#pythonexpression) | Python expression for the function used to label objects in object-based choice lists. |
| `disable others` | boolean or array | When this field is filled, disable the listed other fields (or all). |
| `shuffle` | boolean | Randomize the order of choices. |
| `field metadata` | object | Arbitrary metadata about the field, available in the interview's JSON representation. |

### fieldsSpec

List of inputs shown on one screen. Each item is a field definition, or a `code` item that generates field definitions dynamically. A single field definition may also be given directly (not in a list).

Type: array or [fieldItem](#fielditem)

### metadataBlock

Information about the interview: title, authors, and interview-wide UI configuration. Unknown keys are allowed (metadata may carry arbitrary author-defined entries readable via `interview_metadata()`).

| Key | Type | Description |
|---|---|---|
| `title` | [screenPartText](#screenparttext) | Name of the interview shown in the navigation bar and interview list. |
| `short title` | [screenPartText](#screenparttext) | Abbreviated title shown on small screens. |
| `subtitle` | [screenPartText](#screenparttext) | Description shown in the user's interview list. |
| `description` | [screenPartText](#screenparttext) | Summary of the interview (shown in the interview list and social metadata). |
| `tab title` | [screenPartText](#screenparttext) | Text shown in the browser tab. |
| `authors` | array | List of authors — each a dictionary with `name` and optionally `organization`, or a plain name. |
| `revision_date` | [plainText](#plaintext) or number | Date the interview was last revised (literal date text). |
| `logo` | [htmlText](#htmltext) | Raw HTML shown in place of the title in the navigation bar. |
| `short logo` | [htmlText](#htmltext) | Raw HTML logo used on small screens. |
| `title url` | [urlText](#urltext) | URL opened when the navbar title is clicked. |
| `title url opens in other window` | boolean | Whether the title link opens in a new tab. |
| `navigation bar html` | [htmlText](#htmltext) | Raw HTML inserted into the navigation bar. |
| `exit link` | enum | Behavior of the Exit menu option. |
| `exit url` | [urlText](#urltext) | URL the user is sent to on exit. |
| `exit label` | [screenPartText](#screenparttext) | Custom label for the Exit menu option. |
| `unlisted` | boolean | Hide the interview from the `/list` page. |
| `hidden` | boolean | Hide sessions of this interview from "My Interviews". |
| `tags` | array | Keywords categorizing the interview (literal text). |
| `sessions are unique` | [booleanOrExpression](#booleanorexpression) | Allow only one session per user (requires login). Boolean or Python expression. |
| `temporary session` | boolean | Delete any existing session when a new one starts. |
| `require login` | boolean | Require the user to be logged in. |
| `required privileges` | [stringOrStringList](#stringorstringlist) | Role name(s) allowed to use the interview. |
| `required privileges for listing` | [stringOrStringList](#stringorstringlist) | Role name(s) that see the interview on the `/list` page. |
| `required privileges for initiating` | [stringOrStringList](#stringorstringlist) or null | Role name(s) allowed to start new sessions (or null). |
| `show login` | boolean | Whether to show the Sign in link. |
| `error action` | [actionName](#actionname) | Action/event invoked when an error occurs. |
| `error help` | [screenPartText](#screenparttext) | Guidance text shown on error screens. |
| `date format` | [plainText](#plaintext) | Default format string for dates (literal, e.g. `MM/dd/yyyy`). |
| `time format` | [plainText](#plaintext) | Default format string for times (literal). |
| `datetime format` | [plainText](#plaintext) | Default format string for datetimes (literal). |
| `default language` | [languageCode](#languagecode) | Language assumed for blocks that do not declare one. |
| `social` | object | Open Graph / Twitter card metadata for sharing. |
| `email config` | [identifier](#identifier) | Name of the mail configuration used by this interview. |
| `suppress loading util` | boolean | Skip the automatic import of docassemble.base.util. |
| `pre` | [screenPartText](#screenparttext) |  |
| `submit` | [screenPartText](#screenparttext) |  |
| `post` | [screenPartText](#screenparttext) |  |
| `under` | [screenPartText](#screenparttext) |  |
| `right` | [screenPartText](#screenparttext) |  |
| `footer` | [screenPartText](#screenparttext) |  |
| `help label` | [screenPartText](#screenparttext) |  |
| `continue button label` | [screenPartText](#screenparttext) |  |
| `continue button color` | [bootstrapColor](#bootstrapcolor) |  |
| `resume button label` | [screenPartText](#screenparttext) |  |
| `resume button color` | [bootstrapColor](#bootstrapcolor) |  |
| `back button label` | [screenPartText](#screenparttext) |  |
| `back button color` | [bootstrapColor](#bootstrapcolor) |  |
| `help button color` | [bootstrapColor](#bootstrapcolor) |  |

### objectsSpec

Object declarations: a list of `variable: ClassName` entries (or a single mapping of them). The key is a variable name; the value is a Python class name or expression (e.g. `DAList.using(object_type=Individual)`).

Type: array or object

### featuresBlock

Interview-wide feature toggles and front-end configuration.

| Key | Type | Description |
|---|---|---|
| `navigation` | boolean or any | Show the section navigation bar. |
| `navigation back button` | boolean | Show a back button in the navigation bar. |
| `progress bar` | boolean | Show a progress bar. |
| `show progress bar percentage` | boolean | Display the numeric percentage on the progress bar. |
| `progress bar method` | [plainText](#plaintext) | How progress advances (`default`, `strict`, …). |
| `progress bar multiplier` | number | Fraction of remaining progress consumed per step. |
| `question back button` | boolean | Show a back button on each question screen. |
| `question help button` | boolean | Show help as a button rather than a tab. |
| `hide navbar` | boolean | Hide the navigation bar entirely. |
| `hide standard menu` | boolean | Hide the standard menu items. |
| `javascript` | [filePathList](#filepathlist) | JavaScript file(s) loaded with the interview. |
| `css` | [filePathList](#filepathlist) | CSS file(s) loaded with the interview. |
| `bootstrap theme` | [filePath](#filepath) | Bootstrap theme file replacing the standard styling. |
| `inverse navbar` | boolean | Use the inverse (light-on-dark) navbar style. |
| `small screen navigation` | boolean or any | How section navigation appears on small screens (boolean or `dropdown`). |
| `review button color` | [bootstrapColor](#bootstrapcolor) | Color of review buttons. |
| `review button icon` | [iconName](#iconname) | Icon used on review buttons. |
| `checkin interval` | integer | Milliseconds between browser check-ins with the server. |
| `go full screen` | boolean or any | Go full screen when embedded. |
| `cache documents` | boolean | Cache assembled documents. |
| `pdf/a` | boolean | Produce PDF/A output by default. |
| `tagged pdf` | boolean | Produce tagged PDFs by default. |
| `maximum image size` | integer or [pythonExpression](#pythonexpression) | Default maximum size for uploaded images in pixels (integer, or a Python expression). |
| `image upload type` | enum | Default format for uploaded images. |
| `debug` | boolean | Show debugging information (overrides server default). |
| `labels above fields` | boolean | Place field labels above inputs by default. |
| `floating labels` | boolean | Use floating labels on inputs. |
| `centered` | boolean | Center interview content (set false for full width). |
| `wide side by side` | boolean | Use wide layout for side-by-side fields. |
| `table width` | integer | Character width used when rendering Markdown tables. |
| `use catchall` | boolean | Enable catchall questions for undefined variables. |
| `escape user input` | boolean | Escape HTML in user input. |
| `popover trigger` | [plainText](#plaintext) | Browser event that opens help popovers (e.g. `focus`, `hover`). |
| `disable analytics` | boolean | Turn off analytics features for this interview. |
| `require login` | boolean | Require login to use the interview. |
| `loop limit` | integer | Maximum iterations in interview logic loops. |
| `recursion limit` | integer | Maximum recursion depth in interview logic. |

### sectionsSpec

Navigation sections: a list where each item is a section name (plain text), a `keyword: Display Name` dictionary, or a dictionary with `subsections`.

Type: array

### interviewHelpBlock

Help content shown on every screen's Help tab.

| Key | Type | Description |
|---|---|---|
| `label` | [makoText](#makotext) | Custom label for the Help tab. |
| `heading` | [makoText](#makotext) | Heading above the help content. |
| `content` | [markdownText](#markdowntext) |  |
| `audio` | [filePathList](#filepathlist) |  |
| `video` | [filePathList](#filepathlist) |  |

### defaultScreenParts

Default content for screen regions, applied to every question that does not override them.

| Key | Type | Description |
|---|---|---|
| `title` | [screenPartText](#screenparttext) |  |
| `short title` | [screenPartText](#screenparttext) |  |
| `subtitle` | [screenPartText](#screenparttext) |  |
| `tab title` | [screenPartText](#screenparttext) |  |
| `logo` | [screenPartText](#screenparttext) |  |
| `short logo` | [screenPartText](#screenparttext) |  |
| `pre` | [screenPartText](#screenparttext) |  |
| `submit` | [screenPartText](#screenparttext) |  |
| `post` | [screenPartText](#screenparttext) |  |
| `under` | [screenPartText](#screenparttext) |  |
| `right` | [screenPartText](#screenparttext) |  |
| `footer` | [screenPartText](#screenparttext) |  |
| `help label` | [screenPartText](#screenparttext) |  |
| `back button label` | [screenPartText](#screenparttext) |  |
| `corner back button label` | [screenPartText](#screenparttext) |  |
| `continue button label` | [screenPartText](#screenparttext) |  |
| `resume button label` | [screenPartText](#screenparttext) |  |
| `exit label` | [screenPartText](#screenparttext) |  |
| `exit link` | [plainText](#plaintext) |  |
| `exit url` | [urlText](#urltext) |  |
| `date format` | [plainText](#plaintext) |  |
| `time format` | [plainText](#plaintext) |  |
| `datetime format` | [plainText](#plaintext) |  |

### imageSets

Collections of decoration icons, each with an `attribution` and an `images` dictionary mapping icon names to files.

Type: object

### tableColumns

Column definitions for a `table` block: a list of `Header: expression` dictionaries. The header is Mako text; the value is a Python expression computing the cell value for each `row_item`.

Type: array

### onChangeSpec

Mapping of variable names to Python code run when that variable changes.

Type: object

### translationsSpec

List of translation files (XLSX/XLIFF) providing translated interview text.

Type: array

### questionChoices

Options offered for a multiple-choice question (used with `field:`), or special buttons such as `Exit: exit` / `Restart: restart`. Items may be plain labels (Mako executed), `label: value` dictionaries, or dictionaries with keys like `label`, `value`, `image`, `help`, `default`, `show if`, and `code` for computed lists. Giving a Python expression (string) instead of a list generates the options at runtime.

Type: array or [pythonExpression](#pythonexpression)

### reviewItem

One entry on an answer-review screen. Common shapes: `Edit Label: variable_name` (label is Mako text, value is a variable name), or a dictionary with keys such as `Edit`/`Revisit` (label), `button` (Markdown + Mako for the button area), `fields`, `note`, `html`, `show if`, `action`, `recompute`, `set`, and `undefine`.

Type: object

### reviewSpec

List of review items shown on a review-your-answers screen.

Type: array

