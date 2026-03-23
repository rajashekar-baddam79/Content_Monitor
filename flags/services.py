from .models import Flag, Keyword, ContentItem
from django.utils import timezone
from django.utils.dateparse import parse_datetime


def compute_score(keyword, content):
    kw = keyword.name.lower().strip()
    title = content.title.lower().strip()
    body = content.body.lower().strip()

    if kw == title:
        return 100
    elif kw in title:
        return 70
    elif kw in body:
        return 40
    return 0


def is_suppressed(flag, content):
    # If flag was marked irrelevant and content has not changed, keep it suppressed
    if flag.status == 'irrelevant':
        if flag.last_updated_at_review and content.last_updated <= flag.last_updated_at_review:
            return True
    return False


def run_scan(mock_data):
    keywords = Keyword.objects.all()
    for item in mock_data:

        #  Convert string to datetime before saving
        last_updated_str = item['last_updated'].replace('Z', '+00:00')
        last_updated = parse_datetime(last_updated_str)

        # Save or update the content item in the database
        content, _ = ContentItem.objects.update_or_create(
            title=item['title'],
            source=item['source'],
            defaults={
                'body': item['body'],
                'last_updated': last_updated
            }
        )

        print("last_updated value:", content.last_updated)
        print("last_updated type:", type(content.last_updated))

        for keyword in keywords:

            # Calculate match score
            score = compute_score(keyword, content)

            # Skip if no match at all
            if score == 0:
                continue

            # Check if a flag already exists for this keyword + content pair
            existing_flag = Flag.objects.filter(keyword=keyword, content_item=content).first()

            if existing_flag:

                # If suppressed, skip it
                if is_suppressed(existing_flag, content):
                    continue

                # If content changed after being marked irrelevant, reset to pending
                if existing_flag.status == 'irrelevant':
                    existing_flag.status = 'pending'
                    existing_flag.reviewed_at = None
                    existing_flag.last_updated_at_review = None

                # Update score and save
                existing_flag.score = score
                existing_flag.save()

            else:
                # No flag exists yet, create a new one
                Flag.objects.create(
                    keyword=keyword,
                    content_item=content,
                    score=score,
                    status='pending'
                )


def review_flag(flag_id, new_status):
    flag = Flag.objects.get(id=flag_id)

    # Update status and record when it was reviewed
    flag.status = new_status
    flag.reviewed_at = timezone.now()

    # If marked irrelevant, snapshot the content's last_updated for suppression tracking
    if new_status == 'irrelevant':
        flag.last_updated_at_review = flag.content_item.last_updated
    else:
        # Clear snapshot if marked relevant or pending
        flag.last_updated_at_review = None

    flag.save()
    return flag