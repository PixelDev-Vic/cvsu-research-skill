# Research Home

## Projects
```base
filters:
  and:
    - type == "project"
views:
  - type: table
    name: Projects
    order:
      - file.name
      - status
      - adviser
```

## Chapters
```base
filters:
  and:
    - type == "chapter"
views:
  - type: table
    name: Chapters
    groupBy:
      property: project
      direction: ASC
    order:
      - file.name
      - status
```

## Recent logs
```base
filters:
  and:
    - file.inFolder("Log")
views:
  - type: table
    name: Recent logs
    order:
      - file.name
      - projects
    sort:
      - property: file.name
        direction: DESC
    limit: 7
```

## Sources
![[Sources.base]]
