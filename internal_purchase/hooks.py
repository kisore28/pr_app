app_name = "internal_purchase"
app_title = "Internal Purchase"
app_publisher = "Kisore"
app_description = "Internal Purchase"
app_email = "kisore@gmail.com"
app_license = "mit"
required_apps=["frappe/erpnext"]


fixtures = [
    {
        "dt": "Workflow State",
        "filters": [
            ["name", "in", [
                "Pending Manager Approval",
                "Pending Finance Approval",
                "Cancelled",
                "Draft"
            ]]
        ]
    },
    {
        "dt": "Workflow Action Master",
        "filters": [
            ["name", "in", [
                "Request For Approval",
                "Cancel",
                "Return"
            ]]
        ]
    },
    {
        "dt": "Workflow",
        "filters": [
            ["name", "in", [
                "Purchase Request WorkFlow"
            ]]
        ]
    },
    {
        "dt": "Custom DocPerm",
        "filters": [
            ["name", "in", [
                "uaktq91tvh",
                "shrvsetdd7",
                "s7fa8v7gsg",
                "s7ffibvjl1",
            ]]
        ]
    },
    {
        "dt": "Role",
        "filters": [
            ["name", "in", [
                "PR Manager",
                "PR Finance",
                "PR Requestor"
            ]]
        ]
    }
]



# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "internal_purchase",
# 		"logo": "/assets/internal_purchase/logo.png",
# 		"title": "Internal Purchase",
# 		"route": "/internal_purchase",
# 		"has_permission": "internal_purchase.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/internal_purchase/css/internal_purchase.css"
# app_include_js = "/assets/internal_purchase/js/internal_purchase.js"

# include js, css files in header of web template
# web_include_css = "/assets/internal_purchase/css/internal_purchase.css"
# web_include_js = "/assets/internal_purchase/js/internal_purchase.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "internal_purchase/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "internal_purchase/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "internal_purchase.utils.jinja_methods",
# 	"filters": "internal_purchase.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "internal_purchase.install.before_install"
# after_install = "internal_purchase.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "internal_purchase.uninstall.before_uninstall"
# after_uninstall = "internal_purchase.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "internal_purchase.utils.before_app_install"
# after_app_install = "internal_purchase.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "internal_purchase.utils.before_app_uninstall"
# after_app_uninstall = "internal_purchase.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "internal_purchase.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"internal_purchase.tasks.all"
# 	],
# 	"daily": [
# 		"internal_purchase.tasks.daily"
# 	],
# 	"hourly": [
# 		"internal_purchase.tasks.hourly"
# 	],
# 	"weekly": [
# 		"internal_purchase.tasks.weekly"
# 	],
# 	"monthly": [
# 		"internal_purchase.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "internal_purchase.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "internal_purchase.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "internal_purchase.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["internal_purchase.utils.before_request"]
# after_request = ["internal_purchase.utils.after_request"]

# Job Events
# ----------
# before_job = ["internal_purchase.utils.before_job"]
# after_job = ["internal_purchase.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"internal_purchase.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

