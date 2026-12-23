import { createClient } from "@supabase/supabase-js";
import { auth } from "@clerk/nextjs/server";

export const createSupabaseClient = async () => {
  // const { getToken } = await auth();
  // const accessToken = await getToken({ template: "supabase" }); // optional Clerk template

  return createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      // global: {
      //   headers: {
      //     Authorization: `Bearer ${accessToken}`,
      //   },
      // },
      async accessToken(){
        return ((await auth()).getToken());
      }
    }
  );
};
