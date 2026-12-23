export const dynamic = "force-dynamic";
export const revalidate = 0;
export const runtime = "nodejs";

import React from "react";
import CompanionCard from "@/components/CompanionCard";
import CompanionList from "@/components/CompanionList";
import CTA from "@/components/CTA";
import { getSubjectColor } from "@/lib/utils";

const Page = async () => {
  // Import server actions here (NOT at the top)
  const { getAllCompanions, getRecentSessions } = await import(
    "@/lib/actions/companion.actions"
  );

  const companions = await getAllCompanions({ limit: 3 });
  const recentSessionsCompanions = await getRecentSessions(10);

  return (
    <main>
      <h1>Popular Companion</h1>

      <section className="home-section">
        {companions.map((companion: any) => (
          <CompanionCard
            key={companion.id}
            color={getSubjectColor(companion.subject)}
            {...companion}
          />
        ))}
      </section>

      <section className="home-section">
        <CompanionList
          title="Recently completed sessions"
          companions={recentSessionsCompanions}
          classNames="w-2/3 max-lg:w-full"
        />
        <CTA />
      </section>
    </main>
  );
};

export default Page;
