import argparse
from pathlib import Path
from content_pipeline import ContentPipeline
from prompt_templates import ContentRequest

DEFAULT_TOPIC = 'AI infrastructure energy strategy for data centres'
DEFAULT_AUDIENCE = 'data-centre developers, utilities, investors, and public-sector actors'
DEFAULT_OBJECTIVE = 'Position i@work as a strategic advisor at the intersection of AI growth and energy-system planning.'


def root():
    return Path(__file__).resolve().parents[1]


def req(args):
    return ContentRequest(args.content_type, args.topic, args.audience, args.business_objective)


def run_demo(p):
    r = ContentRequest('linkedin', DEFAULT_TOPIC, DEFAULT_AUDIENCE, DEFAULT_OBJECTIVE)
    print('[Document]', p.document())
    m = p.monitor(r)
    print(m)
    p.save_output('briefs', 'content_need_summary.md', m)
    b = p.brief(r)
    print(b)
    p.save_output('briefs', 'linkedin_ai_infrastructure_brief.md', b)
    f = p.publish(r)
    print(f)
    p.save_output('published', 'linkedin_ai_infrastructure_post.md', f)
    e = p.iterate(f, r.audience)
    print(e)
    p.save_output('evaluations', 'linkedin_ai_infrastructure_evaluation.md', e)
    c = (
        "# Generic vs Custom Comparison\n\n"
        "## Generic baseline\n\n"
        "AI is transforming energy.\n\n"
        "## Custom output\n\n"
        f"{f}\n\n"
        "## Difference\n\n"
        "The custom output uses i@work positioning, energy-sector terminology, "
        "and audience-specific framing."
    )
    print(c)
    p.save_output('comparisons', 'generic_vs_custom_linkedin.md', c)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--demo', action='store_true')
    a.add_argument('--stage', choices=['ingest', 'monitor', 'brief', 'publish', 'compare', 'evaluate'], default='publish')
    a.add_argument('--content-type', dest='content_type', default='linkedin',
                   choices=['linkedin', 'website', 'outreach_email', 'executive_brief', 'market_note'])
    a.add_argument('--topic', default=DEFAULT_TOPIC)
    a.add_argument('--audience', default=DEFAULT_AUDIENCE)
    a.add_argument('--business-objective', dest='business_objective', default=DEFAULT_OBJECTIVE)
    args = a.parse_args()

    p = ContentPipeline(str(root()), demo_mode=args.demo)
    if args.demo:
        run_demo(p)
        return
    r = req(args)
    if args.stage == 'ingest':
        print(p.document())
    elif args.stage == 'monitor':
        print(p.monitor(r))
    elif args.stage == 'brief':
        print(p.brief(r))
    elif args.stage == 'publish':
        print(p.publish(r))
    elif args.stage == 'compare':
        run_demo(ContentPipeline(str(root()), demo_mode=True))
    elif args.stage == 'evaluate':
        content = (root() / 'outputs/published/linkedin_ai_infrastructure_post.md').read_text(encoding='utf-8')
        print(p.iterate(content, r.audience))


if __name__ == '__main__':
    main()
