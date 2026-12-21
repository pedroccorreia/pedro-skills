# Compatibility, Migrations & Safe Delivery
- **Expand -> Migrate -> Contract**: Make additive schema/API changes first, deploy readers/writers that tolerate both old and new shapes, backfill, then remove legacy columns/fields in a follow-up change.
- **Deploy order over permanent flags**: When safe ordering (`DB migration -> backend -> frontend`) ships cleanly without runtime branching, prefer deploy order over long-lived feature flags.
