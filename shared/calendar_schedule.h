#pragma once
#include "agenda.h"
#include "schedule.h"

namespace home {
// Called only after a successful fetch. A failed fetch keeps its normal retry
// deadline, so an ended event in the retained cache cannot cause a retry loop.
inline int64_t calendarRefreshAt(const CalendarCache& cache,int64_t now,int interval){
    int64_t next=now+interval;
    for(int i=0;i<cache.count&&i<MAX_EVENTS;i++)
        next=std::min(next,std::max(now+1,cache.events[i].end));
    return next;
}

inline bool agendaExpiredSinceDraw(const CalendarCache (&caches)[2],const Config& config,int64_t drawnAt,int64_t displayAt){
    for(int i=0;i<2;i++){
        if(!calendarEnabled(config,i))continue;
        const auto& cache=caches[i];
        if(cache.version!=1||cache.source!=textIdentity(calendarUrlAt(config,i))||!cache.updated)continue;
        for(int j=0;j<cache.count&&j<MAX_EVENTS;j++)
            if(cache.events[j].end>drawnAt&&cache.events[j].end<=displayAt)return true;
    }
    return false;
}
}
