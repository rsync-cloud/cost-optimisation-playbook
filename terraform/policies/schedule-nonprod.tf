# Example: Schedule non‑production EC2 instances to stop at night
# This is a template - adjust as needed.
variable "environment" {
  type = string
}

resource "aws_autoscaling_schedule" "night_stop" {
  count                  = var.environment != "prod" ? 1 : 0
  scheduled_action_name  = "stop-at-night"
  autoscaling_group_name = aws_autoscaling_group.example.name
  recurrence             = "0 20 * * *"
  min_size               = 0
  max_size               = 0
  desired_capacity       = 0
}

resource "aws_autoscaling_group" "example" {
  # placeholder
}
