#include "full-preview-model.hpp"
#include <cassert>
int main(){
 for(unsigned i=0;i<42;i++){
 auto &it=pbz_wording::byCore(i);
 assert(it.coreIndex==i && (unsigned char)*it.label>127 && (unsigned char)*it.help>127);}
 int count=0;
 for(auto &g:pbz_original_preview::material_groups)
 for(unsigned j=0;j<g.count;j++){assert((unsigned char)*g.names[j]>127);count++;}
 assert(count==62);
}
