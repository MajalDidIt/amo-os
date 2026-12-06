"""Owner-declared task requirements; this module recommends but never connects a provider."""

CAPABILITIES=frozenset({'image_understanding','image_generation','coding','web_access','long_documents'})
SENSITIVITIES=frozenset({'public','internal','confidential','financial'})
SENSITIVITY_ORDER=('public','internal','confidential','financial')
REASONING={1:'routine',2:'standard',3:'substantial analysis',4:'human-critical'}


def declaration(data):
    keys={'task_level','data_sensitivity','capability_needs'}
    if not keys.intersection(data):
        return None  # Existing orders remain honestly unclassified.
    level=data.get('task_level')
    sensitivity=data.get('data_sensitivity')
    needs=data.get('capability_needs',[])
    if type(level) is not int or level not in REASONING:
        raise ValueError('Choose a task difficulty from 1 to 4.')
    if not isinstance(sensitivity,str) or sensitivity not in SENSITIVITIES:
        raise ValueError('Choose a supported data sensitivity.')
    if not isinstance(needs,list) or len(needs)>len(CAPABILITIES) or any(
        not isinstance(x,str) or x not in CAPABILITIES for x in needs
    ) or len(set(needs))!=len(needs):
        raise ValueError('Choose distinct supported capability requirements.')
    return dict(level=level,sensitivity=sensitivity,capabilities=sorted(needs))


def follow_up(parent_requirements, requested):
    """A roadmap work order may tighten, but never lower, its Owner-declared source floor."""
    if not parent_requirements:
        return requested
    if requested is None:
        return dict(parent_requirements)
    if (requested['level'] < parent_requirements['level'] or
            SENSITIVITY_ORDER.index(requested['sensitivity']) <
            SENSITIVITY_ORDER.index(parent_requirements['sensitivity']) or
            not set(parent_requirements['capabilities']).issubset(requested['capabilities'])):
        raise ValueError('Roadmap work order cannot broaden authority by lowering its source task requirements.')
    return requested


def assess(run):
    requirements=run.get('task_requirements')
    if not requirements:
        return dict(classification='unknown',decision='local_draft',required_reasoning='unknown',
                    sensitivity='unknown',unsupported_capabilities=[],cloud_allowed=False,
                    reason='Legacy order: requirements were not declared; current local-only draft route is unchanged.')
    level=requirements['level']
    sensitivity=requirements['sensitivity']
    unsupported=requirements['capabilities']
    blocked=level==4 or sensitivity=='financial' or bool(unsupported)
    reason=('Human review is required for critical or financial work.' if level==4 or sensitivity=='financial' else
            'This local text runner cannot meet every declared capability.' if unsupported else
            'Bounded local text draft only; independent QA and Owner gates remain.')
    return dict(classification='owner-declared',decision='manual_only' if blocked else 'local_draft',
                required_reasoning=REASONING[level],sensitivity=sensitivity,
                unsupported_capabilities=unsupported,cloud_allowed=False,reason=reason)
