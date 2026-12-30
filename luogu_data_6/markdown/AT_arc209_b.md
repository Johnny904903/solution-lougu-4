# AT_arc209_b [ARC209B] Minimize Even Palindrome

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc209_b

## 题目描述

对于一个仅由小写英文字母组成的字符串 $s$，令 $f(s)$ 表示 $s$ 中长度为偶数的回文子串的数目。更具体地说，$f(s)$ 是满足以下所有条件的整数对 $l, r$ 的数量：

- $1 \leq l \leq r \leq |s|$。
- $r - l + 1$ 是偶数。
- $s_l s_{l+1} \cdots s_{r}$ 是回文串。

给定一个仅由小写英文字母组成的字符串 $S$，输出一个通过重新排列 $S$ 中字符得到的字符串 $S'$，使得 $f(S')$ 最小。

你将会得到 $T$ 组测试数据。请分别求解。

## 输入格式

输入从标准输入读取，格式如下：

> $T$  $\text{case}_1$  $\text{case}_2$  $\vdots$  $\text{case}_T$

每组测试数据格式如下：

> $S$

## 输出格式

输出共 $T$ 行。

第 $i$ 行输出一行字符串，为通过重新排列 $S$ 得到的某一个 $S'$，使得 $f(S')$ 最小。如果有多个满足要求的 $S'$，输出其中任意一个均可。

## 样例

### 样例输入 #1

```text
3
see
xxxxxy
abracadabra
```

### 样例输出 #1

```text
ese
xxxyxx
abracadabra
```

## 提示

### 样例解释 1

对于第一组测试数据，$S$ 的所有排列结果为 `see`、`ese`、`ees`。其中，只有 `ese` 能使 $f(S’)$ 最小，因此输出它。

对于第二组测试数据，例如输出 `xxyxxx` 也是符合条件的。

### 约束条件

- $1 \leq T \leq 10^5$
- $2 \leq |S| \leq 2 \times 10^5$
- $S$ 仅包含小写英文字母。
- 所有测试数据中 $|S|$ 的和不超过 $2 \times 10^5$。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：[ARC209B] Minimize Even Palindrome

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-08-08 17:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/92i137ux

找性质题。

### 思路：

显然，发现一个偶回文串中间会出现两个相邻的相同字符。

先考虑能否构造出一个串相邻字符不同，显然充要条件是 $\max cnt_i \le n - \max cnt_i + 1$，此时没有偶回文串：

- 具体构造考虑，每次选择两个出现次数最多的字符插到后面；实现的话可以每次扫一遍或者用堆做是 $O(n|S|)$ 或者 $O(n \log |S|)$。

否则 $\max cnt_i > n - \max cnt_i + 1$ 时，显然是把 $\max cnt_i$ 对应的字符 $c$ 分成若干段，显然一段长度为 $len$ 的相同段造成的贡献是 $O(len^2)$ 的，所以显然若要划分为 $p$ 段的话，应该是一堆长度为 $\lfloor \frac{cnt_c}{p} \rfloor$ 或者 $\lfloor \frac{cnt_c}{p} \rfloor + 1$ 的。

但是这样还不是最优，因为考虑 `aabaabaa`，此时存在着以中间 $aa$ 开始的拼接其它外面段的偶数回文串，怎么避免呢？显然若每个段长都是奇数，那么就不可能以它为中心出现别的偶数回文串。

同时注意到对于两个偶回文串 $len, len$，改成 $len - 1, len + 1$ 后它们内部的偶回文串数量之和是不变的，还改变了两个偶数段的奇偶性。

于是判断一下偶数段数量的奇偶性即可，如果是奇数则剩下一个偶数段放到最后也不会造成贡献。

时间复杂度是 $O(n)$。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define add(x, y) ((x + y >= mod) ? (x + y - mod) : (x + y))
#define dec(x, y) ((x - y < 0) ? (x - y + mod) : (x - y))
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 2e5 + 10, M = 26;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int T, n, mx, id;
char s[N];
int cnt[M];
inline void solve1(){
	priority_queue<pair<int, char>> Q;
	for(int i = 0; i < M; ++i)
	  if(cnt[i])
	    Q.push({cnt[i], (char)('a' + i)});
	while((int)Q.size() >= 2){
		auto x = Q.top();
		Q.pop();
		auto y = Q.top();
		Q.pop();
		putchar(x.se);
		putchar(y.se);
		if(x.fi > 1)
		  Q.push({x.fi - 1, x.se});
		if(y.fi > 1) 
		  Q.push({y.fi - 1, y.se});
	}
	if(!Q.empty()){
		assert(Q.top().fi == 1);
	    putchar(Q.top().se);
	}
	putchar('\n');
}
inline void solve2(){
	int p = n - mx + 1;
	int y = mx % p, x = p - y;
	int len = mx / p;
	assert(len * x + (len + 1) * y == mx);
	int c1 = 0, c2 = 0, c3 = 0, c4 = 0, end = 0; // len - 1, len, len + 1, len + 2, end
	if(len & 1){
		c2 += x;
		c2 += (y >> 1);
		c4 += (y >> 1);
		if(y & 1)
		  end = len + 1;
	}
	else{
		c3 += y;
		c1 += (x >> 1);
		c3 += (x >> 1);
		if(x & 1)
		  end = len;
	}
	stack<char> stk;
	for(int i = 1; i <= n; ++i)
	  if(s[i] - 'a' != id)
	    stk.push(s[i]);
	while(c1--){
		for(int i = 1; i <= len - 1; ++i)
		  putchar('a' + id);
		if(stk.size())
		  putchar(stk.top()), stk.pop();
	}
	while(c2--){
		for(int i = 1; i <= len; ++i)
		  putchar('a' + id);
		if(stk.size())
		  putchar(stk.top()), stk.pop();
	}
	while(c3--){
		for(int i = 1; i <= len + 1; ++i)
		  putchar('a' + id);
		if(stk.size())
		  putchar(stk.top()), stk.pop();
	}
	while(c4--){
		for(int i = 1; i <= len + 2; ++i)
		  putchar('a' + id);
		if(stk.size())
		  putchar(stk.top()), stk.pop();
	}
	if(end){
		for(int i = 1; i <= end; ++i)
		  putchar('a' + id);
	}
	putchar('\n');
}
inline void solve(){
	scanf("%s", s + 1);
	n = strlen(s + 1);
	for(int i = 0; i < M; ++i)
	  cnt[i] = 0;
	for(int i = 1; i <= n; ++i)
	  ++cnt[s[i] - 'a'];
	mx = id = 0;
	for(int i = 0; i < M; ++i){
		if(cnt[i] > mx){
			mx = cnt[i];
			id = i;
		}
	}
	if(mx <= n - mx + 1)
	  solve1();
	else
	  solve2();
}
int main(){
	T = read();
	while(T--)
	  solve();
	return 0;
}
```

---

### 题解 2：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：2024ing（UID 1112408）
- 发布时间：2026-08-01 15:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eioahh01

考虑对于字母两两互异的情况，答案为零。  
如果字母出现次数最大值小于等于总数除二上取整，必定可以构造出方案，使得满足两两互异的要求。  
否则，问题转化成把字母最大值划分成若干段，中间段长度为奇数，求最小偶串长度。  

考虑一个长度为 $x$ 的连续段，贡献的偶串个数为 $\frac 14 x^2$ 或 $\frac 14x^2-\frac 14$。（这个源自于等差数列求和公式）  
当 $x$ 为奇数时，$f(x+1)-f(x)=\frac 14(2x+2)=\frac 12(x+1)$。  
当 $x$ 为偶数时，$f(x+1)-f(x)=\frac 12(x)$。  
我们无法接受中间的连续段为偶数。  
注意到奇数-偶数-奇数过程中差值相同，考虑优先队列贪心，中间的一次将两个，两边的一次加一个，仍然满足单调特性。  

过不了？  
思考贪心中，如果增添值相等时，我们应该对优先队列进行第二关键字排序。  
考虑还是应当优先考虑限制更紧的，避免错过两个捆绑但相对优秀的东西。  

```cpp
//2024ing
#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
const int N=200999,K=30;
char S[N]; int n;
vector<char> g[N]; 
struct nd{int p,x;} num[K];
bool cmp(nd a,nd b){return a.x<b.x;}
struct sr{
    int add,cur,pos;
    bool db;
    bool operator <(const sr &rhs)const{
    	if(add==rhs.add) return db<rhs.db;
        return add>rhs.add;
    }
} ans[N];
bool cmp2(sr a,sr b){return a.pos<b.pos;}
priority_queue<sr> pq;
int main(){
    int T; scanf("%d",&T);
    while(T--){
        scanf("%s",S+1),n=strlen(S+1);
        for(int i=0;i<=25;i++) num[i]={i,0};
        for(int i=1;i<=n;i++) ++num[S[i]-'a'].x;
        sort(num,num+26,cmp);
        if(num[24].x==0){
        	while(num[25].x) --num[25].x,putchar('a'+num[25].p);
        	putchar('\n');
        }else if(num[25].x<=(n+1)/2){
            int t=num[25].x;
            for(int i=0,cur=0;i<=24;i++){
                while(num[i].x>0){
                    ++cur,--num[i].x;
                    if(cur>t) cur=1;
                    g[cur].push_back(num[i].p+'a');
                }
            }
            for(int i=1;i<=t;i++){
                putchar('a'+num[25].p);
                while(!g[i].empty()) putchar(g[i].back()),g[i].pop_back();
            }
            putchar('\n');
        }else{
            int t=num[25].x,q=n-t+1,it=0;
            for(int i=0;i<25;i++) while(num[i].x>0)
                --num[i].x,g[0].push_back(num[i].p+'a');
            for(int i=1;i<=q-2;i++) --t,pq.push((sr){1,1,i,1});
            --t,--t,pq.push({1,1,0,0}),pq.push({1,1,q-1,0});
            while(t){
                while(t==1&&pq.top().db==1) ans[++it]=pq.top(),pq.pop();
                sr tp=pq.top(); pq.pop();
                int cnt;
                if(tp.db==0) cnt=1; else cnt=2;
                t-=cnt;
                tp.cur+=cnt;
                tp.add=(tp.cur+1)>>1;
                // printf("{%d %d %d %d} %d\n",tp.add,tp.cur,tp.pos,tp.db,t);
                pq.push(tp);
            }
            while(!pq.empty()) ans[++it]=pq.top(),pq.pop();
            sort(ans+1,ans+it+1,cmp2);
            // for(int i=1;i<=it;i++) printf("%d %d\n",ans[i].pos,ans[i].cur);
            for(int i=1;i<=q-1;i++){
                for(int j=1;j<=ans[i].cur;j++) putchar(num[25].p+'a');
                putchar(g[0].back()),g[0].pop_back();
            }
            for(int j=1;j<=ans[q].cur;j++) putchar(num[25].p+'a');
			      putchar('\n');
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：Louis_1346（UID 515836）
- 发布时间：2026-01-29 19:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ltgl9qxk

~~想了 20 分钟不会，发现原来是 adhoc。~~

根据回文串的中心子串也是回文串的性质，我们容易想到应该是使得相邻的两个字符不一样。

考虑最多的字符个数 $cnt_x$，如果小于总长度的一半就一定构造出一组没有回文串的字符串，否则只能考虑将所有字母平均分配，在中间插入其他字符。证明平均分配可以使用和定差小积大解决。

注意到可能分配长度时偶数的时候，如果两边字母相等可能生成更多的偶数回文串，考虑将两个长度为 $len$ 的偶数调整为 $len-1$ 和 $len+1$，推一下可以发现答案不变，同时长度都变成奇数了，一定不劣。

最后仍然可能剩下一个偶数，构造是放在序列的一边即可。

复杂度 $O(n)$。

---

### 题解 4：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：Solwek（UID 684960）
- 发布时间：2025-11-11 14:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/crvbb7zb

神秘 ad-hoc。

先思考一下字符只有 $a,b$ 咋做。

先钦定 $cnt_a\ge cnt_b$，那么考虑 $b$ 分开放，把 $b$ 当作分隔符，大概是这样：

$$aaa\ b\ aaa\ b\ aaa\ b\ aaa$$

但是真的是平均分吗？

你考虑 $aaaa,aaaa$ 和 $aaa,aaaaa$ 哪个优，发现是后者更加优秀，所以分配的长度要尽可能是奇数，这个可以轻松调整。

感性理解一下这个肯定是最优的！


那么考虑有其他字符怎么做，发现还是可以一样去做，先钦定 $cnt_a\ge cnt_b\ge \dots\ge cnt_z$，把 $b,c,\dots,z$ 全部当作上面的 $b$，也就是分隔符，为了让他们之间都不产生贡献，所以我们轮流放，大概是这个样子：

$$aaa\ b\ aaa\ c\ aaa\ d\ aaa\ b\ aaa\ c\ aaa$$

感性理解一下也是对的，那就做完了。

[代码](https://atcoder.jp/contests/arc209/submissions/70830667)。

---

### 题解 5：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：i_love_xqh（UID 880688）
- 发布时间：2025-12-16 14:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j2frssg2

假设 $c$ 是 $s$ 中出现次数最多的字符，并出现了 $A$ 次，其他字符出现了 $B$ 次。

首先考虑 $A\le B$，比较显然存在策略使得 $f(s')=0$。

然后是 $A>B$，设只考虑 $S$ 中只包含 $c$ 的偶回文子串个数为 $g(S)$，那么显然有 $f(S)\ge g(S)$。考虑将 $s$ 重排使得 $g(s')$ 最小且 $f(s')=g(s')$，那么 $s'$ 即为答案。

再设 $h(n)$ 表示 $n$ 个 $c$ 组成字符串的 $f$ 值，那么有 $h(2m)=m^2,h(2m+1)=m(m+1)$。显然将 $c$ 划分段数越多越好，即分割成 $B+1$ 个连续段，设 $l_i$ 分别表示每段的长度，那么 $\displaystyle g(s')=\sum_{i=1}^{B+1}h(l_i)$，注意到 $h$ 是一个凸函数，满足 $\displaystyle h(a)+h(b)\ge 2h\left(\frac{a+b}{2}\right)$，所以我们又希望 $l_i$ 尽量接近。

设 $A=k(B+1)+r(0\le r\le B)$，那么 $l_i$ 中有 $r$ 个 $k+1$ 和 $(B+1-r)$ 个 $k$。现在已经达成 $g(s')$ 最小的条件，则还需要满足 $f(s')=g(s')$。影响因素是当 $l_i$ 为偶数时计算了包含第 $i$ 段的答案，那么考虑让 $l_i$ 尽量为奇数。注意到当 $a$ 是偶数时 $2h(a)=h(a-1)+h(a+1)$，所以当 $l_i$ 中有多个偶数时便可以将其中两个变成奇数。所以最终只会剩下至多一个偶数，让其为开头即可。

---

### 题解 6：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：Timmylyx（UID 750943）
- 发布时间：2025-11-15 22:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tn4l6v85

分类讨论。（下面定义众数为字符串内出现次数**大于一半**）

### Case 1 区间内不存在众数

如果区间内不存在众数，那么一定可以找到一个经过重排列的字符串 $T$，使得任意 $T$ 中的两个相邻字符都不一样。

那么注意到，长度为偶数的回文串存在相邻两个字符相等的情况，所以这里不存在长度为偶数的回文串。

那么关键在于如何构造 $T$。

简单的做法是使用一个优先队列维护每个字符及其出现次数，每次取出最多的两个字符删掉，不难证明这样一定能够删得只剩下不超过 $1$ 个字符。

然后如果还剩一个字符，那么把它取出来加入 $T$ 末尾（初始 $T$ 为空）。

接着，对于我们取出的每对字符 $(a,b)$，如果 $T$ 的末尾为 $a$，则将 $ba$ 插入末尾，否则把 $ab$ 插入末尾。

可以发现，这样的 $T$ 一定合法。

### Case2 区间内存在众数

如果区间内存在众数，那么考虑用非众数分割众数（下假设 $a$ 为众数，$b$ 为非众数）。

那么对于其中一个小块包含 $x$ 个 $a$，那么对答案的贡献为 $f(x)=\sum [1\le i\le x ~\&~ 2|i](x-i+1)$。

那么观察发现，这个序列是基于 $[1,x]$ 的和变化而成的，那么尽量要平均分配 $a$ 到 $cnt_b+1$ 个块里。

举例：
$f(6)=1+3+5,f(8)=1+3+5+7,f(7)=2+4+6$ 而 $f(6)+f(8)=25,2*f(7)=24$。

再比如说 $f(5)=2+4$ 而 $f(5)+f(7)=18,2*f(6)=18$。

但是不排除长度为偶数的块产生的跨越块的回文偶子串，如 $aabaabaa$。

但是例子 $2$ 给了我们充足的启示，我们可以将两个 $2f(2n)$ 换成 $f(2n-1)+f(2n+1)$ 通过这个方法，可以把偶长度的块降低成 $1$ 个，把它放到最后即可。

如 $aabaabaa$ 变为 $abaaabaa$。

于是做完了。（上面 $f$ 的严谨证明非常简单，就交给你们了）

代码：[AC 记录](https://atcoder.jp/contests/arc209/submissions/70829797)

---

### 题解 7：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：MPLN（UID 1227383）
- 发布时间：2025-11-11 15:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1e0wy485

在 div.1 算水题？

首先考虑偶数长度回文串的共性，其最中间的相同字符数量至少为 $2$，且是偶数（左右对称）。

所以我们要尽量避免偶数长度的相同字符连续串。

先统计一下每种字母的出现次数 $cnt_c$。

## Case 1

$\max(cnt_c)\le n-\max(cnt_c)+1$。

显然可以构造字符串，使得任意两个相邻字符不同，这样的字符串不会存在任何偶数长度回文串。

构造这个字符串如果懒得分讨，所以可以这样：搞一个优先队列，不断弹出出现次数最多的两个字符放入字符串尾部，出现次数减一，然后再放回优先队列。可以做成 ```pair<int,char>```，进一步保证相邻字符不同。

## Case 2

$\max(cnt_c)> n-\max(cnt_c)+1$。

就相当于出现次数最多的字符全部连在一起，然后用其它字符将其分割成若干段。

显然长度为 $len$ 的段内的回文串数量是 $len^2$ 级别的，因此要尽量让每段长度平均，可以初步分成若干长度 $l$ 和若干长度 $l+1$ 的段。

此外我们要尽量避免分出偶数长度段，否则可能跟别的又搞出回文串。

发现对于两个长度为 $len$ 的段，且 $len$ 为偶数，我们把其重新分成 $len-1$ 和 $len+1$ 的段，两个段内**偶数长度回文串数量加起来不变**。而且还让两个都变成奇数长度，非常优秀。那么我们不断这样做，直到剩下至多一个偶数长度的段。

剩下这个怎么办？把它放到整个字符串最右边就行了，这样不可能造出新的偶数长度回文串。

时间复杂度 $O(n\operatorname{log}n)$ 或 $O(n)$，取决于实现。

---

### 题解 8：题解：AT_arc209_b [ARC209B] Minimize Even Palindrome

- 作者：Engulf（UID 482728）
- 发布时间：2026-08-05 20:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dlbhctmx

记出现次数最多的字符是 $c$，出现次数为 $x$。

如果 $x \le \left\lceil\dfrac{n}{2}\right\rceil$，可以做到任意相邻字符均不同，此时含 $0$ 个偶数长度回文串。

否则，我们要将 $x$ 个字符插入 $n-x$ 个字符形成的 $n-x+1$ 个空隙中，且要最小化偶数长度回文串。

一开始可以先塞 $n-x+1$ 个，然后字符串形如

$$
c {\color{red}g} c {\color{red}g} c{\color{red}g} c{\color{red}g} c{\color{red}g} c{\color{red}g} c{\color{red}g} c{\color{red}g} c{\color{red}g} c
$$

$g$ 是任意非 $c$ 字符。

剩下的 $c$ 不可避免地会和其他 $c$ 相邻。如果中间出现偶数个 $c$ 就会产生一个偶回文中心，还有可能往两侧扩散，不优。而若一次插入两个 $c$，形如 $ccc$ 的，只会新增 $2$ 个偶回文串，而且绝对不会往两侧扩散，很理想。

如果剩余奇数个 $c$，先扔到开头或结尾。

剩下的每次决策 $2$ 个，寻找新增 $2$ 个 $c$ 增量最小的空位，这个可以用堆维护。

$n$ 个 $c$ 的偶回文子串个数：

$$
\begin{aligned}
&\sum_{i=1}^{\left\lfloor\frac{n}{2}\right\rfloor}(n+1-2i)\\
=&\left\lfloor\dfrac{n}{2}\right\rfloor(n+1)-\left(1+\left\lfloor\dfrac{n}{2}\right\rfloor\right)\left(\left\lfloor\dfrac{n}{2}\right\rfloor\right)\\
=&\left\lfloor\dfrac{n}{2}\right\rfloor\left(n-\left\lfloor\dfrac{n}{2}\right\rfloor\right)\\
=&\left\lfloor\dfrac{n}{2}\right\rfloor\left\lceil\dfrac{n}{2}\right\rceil
\end{aligned}
$$

$\Theta(n\log n).$

:::success[实现]
```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int tt; cin >> tt;
    while (tt--) {
        string s; cin >> s;
        map<char, int> mp;
        for (char c: s) mp[c]++;
        set<pair<int, char>, greater<>> st;
        for (auto [x, y]: mp) st.emplace(y, x);

        string ans;

        if (st.begin()->first * 2 <= s.size() + 1) {
            while (!st.empty()) {
                auto it = st.begin();
                if (!ans.empty() && it->second == ans.back()) it++;

                auto [x, c] = *it; st.erase(it);
                ans += c;
                if (--x) st.emplace(x, c);
            }
        } else {
            auto [x, c] = *st.begin(); st.erase(st.begin());
            string t;
            for (auto [xx, cc]: st) t += string(xx, cc);

            int m = t.size() + 1;
            vector<int> a(m, 1);
            a[0] = a[m - 1] = 0;

            int res = x - m + 2;

            if (m == 1) a[0] = x, res = 0;
            else if (res & 1) a[0]++, res--;
            else a[0]++, a[m - 1]++, res -= 2;

            auto f = [](int x) {return x / 2 * ((x + 1) / 2);};

            priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> q;

            for (int i = 0; i < m; i++)
                q.emplace(f(a[i] + 2) - f(a[i]), i);

            while (res) {
                auto [v, i] = q.top(); q.pop();
                a[i] += 2; res -= 2;
                q.emplace(f(a[i] + 2) - f(a[i]), i);
            }

            for (int i = 0; i < m; i++) {
                ans += string(a[i], c);
                if (i + 1 < m) ans += t[i];
            }
        }

        cout << ans << "\n";
    }
    return 0;
}
```
:::

---

