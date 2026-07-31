# Example: Use a null_resource to represent scheduling logic.
# In a real module, you would attach this to an actual autoscaling group.
variable "environment" {
  type    = string
  default = "dev"
}

resource "null_resource" "night_stop" {
  count = var.environment != "prod" ? 1 : 0

  triggers = {
    action = "stop-at-night"
  }
}
