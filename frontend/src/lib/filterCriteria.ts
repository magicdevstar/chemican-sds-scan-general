import { User } from "@/interfaces/vuex/user";
import { StatusId } from '@/lib/enum';

// Define an interface for the filter criteria
export interface FilterCriteria {
  status: StatusId | null;
  uploadUsers: User | null;
}