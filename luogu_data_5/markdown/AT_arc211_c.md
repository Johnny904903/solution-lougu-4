# AT_arc211_c [ARC211C] Forest

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc211_c

## 题目描述

给定一个正整数 $N$，一个长度为 $N$ 的只由 `#` 和 `.` 组成的字符串 $S$，以及一个长度为 $N$ 的正整数序列 $R=(R_1,R_2,\dots,R_N)$。

有一个由 $N$ 个区域组成的森林，这些区域从左到右按 $1,2,\dots,N$ 排列。

有些区域长有树。具体地说，当且仅当 $S$ 的第 $i$ 个字符是 `#` 时，第 $i$ 区域有树。保证下述操作至少可以进行一次。

你可以重复进行如下操作任意次：

- 选取两个没有树的区域。设从左到右选中的区域编号为 $i$ 和 $j$（$i < j$）。那么区间 $i$ 到 $j$ 之间所有有树的区域的树都会被移除，并获得奖励 $R_i+R_j$。

注意，不能进行不会移除任何树的操作。

请你求出能使总奖励最大化的方案中，**第一次操作**可以有多少种选择方法。若两个选择方案中存在至少一个区域编号某一个被选中，另一个没被选中，则认为两种方案不同。

## 输入格式

输入格式如下：

> $N$  $S$  $R_1$  $R_2$  $\dots$  $R_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
8
...###..
20 25 1 1 30 2 1 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5
.#.#.
211 182 192 182 211
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
11
#..#.##.#..
192 192 192 211 182 192 182 192 182 211 182
```

### 样例输出 #3

```text
3
```

## 提示

### 样例解释 1

共存在 6 种第一次操作方式如下：

- 选择区域 $1$ 和 $7$，移除区域 $4,5,6$ 的树，获得奖励 $21$。
- 选择区域 $1$ 和 $8$，移除区域 $4,5,6$ 的树，获得奖励 $21$。
- 选择区域 $2$ 和 $7$，移除区域 $4,5,6$ 的树，获得奖励 $26$。
- 选择区域 $2$ 和 $8$，移除区域 $4,5,6$ 的树，获得奖励 $26$。
- 选择区域 $3$ 和 $7$，移除区域 $4,5,6$ 的树，获得奖励 $2$。
- 选择区域 $3$ 和 $8$，移除区域 $4,5,6$ 的树，获得奖励 $2$。

无论选择哪一种操作，所有的树都会被移除，因此无法进行第二次操作。最大总奖励为 $26$。

### 样例解释 2

最大总奖励为 $825$。

注意目标不是最大化第一次操作获得的奖励。如果一开始选择区域 $1$ 和 $5$，可以获得 $422$ 的奖励，但之后不能再进行任何操作，因此总奖励不能达到 $825$。

### 约束条件

- $3\leq N\leq 2\times 10^5$
- $S$ 的长度为 $N$，且每个字符都是 `#` 或 `.`。
- $1\leq R_i\leq 10^9$，$1\leq i\leq N$
- 至少可以进行一次操作。
- $N$ 和 $R_i$ 都为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc211_c [ARC211C] Forest

- 作者：CommandSR（UID 844860）
- 发布时间：2026-09-02 09:14
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/eeckwjcn

好题。

## Solution

为方便处理和讲解，视 `#` 为 $1$，`.` 为 $0$。

首先最左边和最右边的 $1$ 没用，直接删了。

然后你发现对于极长的 $0$ 或 $1$ 连续段，只有其中的最大值是有用的，选剩下的值只会更劣。

于是序列变成了 $0101\dots01010$ 这样，我们记录每一个 $0$ 或 $1$ 所代表的连续段的最大值 $mx_i$ 和最大值出现次数 $cnt_i$。

然后你发现一定是每次只删掉一个 $1$ 最优，因为你对 $01010$ 直接操作显然不如分成两个 $010$ 操作。

因为每次只删一个 $1$，所以扩展时每一个 $0$ 至少都要被贡献一遍。而剩下的一部分贡献是我们可以钦定的。

我们尽可能让全局最大值贡献次数最多。

如果全局最大值出现在 $0$ 里，那么就是以这个 $0$ 为端点，每次扩展一步，每次都可以加上全局最大值的贡献。

如果全局最大值出现在 $1$ 里，那么我们对这个 $1$ 两边的 $0$ 先操作，你就把这个 $1$ 变成了 $0$，然后你再以它为端点一直扩展。

又因为题目让我们求第一次操作的方案数。而第一次操作只能是操作一对 $010$，所以所有**出现全局最大值**的 $010$ 都是答案，记第一个 $0$ 是 $i$，方案数是 $cnt_i cnt_{i+2}$。将所有这样的 $010$ 方案数累加即可。

## Code

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define pb push_back
#define sz(x) ((int)x.size())
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
void ckmax(int &x,int y) {x=(x>y)?(x):(y);}
void ckmin(int &x,int y) {x=(x<y)?(x):(y);}
const int N = 2e5 + 5;
int n, a[N], mx[N], cnt[N], m, MX;
string s;
void sol() {
	cin >> n >> s; s = " " + s;
	int L = n, R = 1;
	F(i, 1, n) {
		cin >> a[i];
		if (s[i] == '.') R = i, L = min(L, i); 
	}
	F(i, L, R) {
		if (i == L || s[i] != s[i-1]) mx[++m] = a[i], cnt[m] = 1;
		else {
			if (a[i] > mx[m]) mx[m] = a[i], cnt[m] = 1;
			else if (a[i] == mx[m]) ++cnt[m];
		}
		ckmax(MX, mx[m]);
	}
	int ans = 0;
	for (int i = 1; i <= m-2; i += 2) {
		if (max(max(mx[i], mx[i+1]), mx[i+2]) == MX) ans += cnt[i] * cnt[i+2];
	}
	cout << ans << '\n';
}
signed main() {
	int T = 1; 
	F(_, 1, T) sol();
	return 0;
}
```

---

### 题解 2：题解：AT_arc211_c [ARC211C] Forest

- 作者：Aux_sky（UID 1096250）
- 发布时间：2025-12-04 21:55
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/yp6p3olu

## 题意：

::::info[本文对题面的修改]
  把原串 $S$ 写为 $01$ 串的形式，其中 $0$ 代表字符"."，即没有树；$1$ 代表字符"#"，即包含树。
::::

给定一个长度为 $n$ 的 $01$ 串 $S$ 和数组 $R$，每次可以选择 $S$ 的一个子串 $S_l,S_{l+1},...,S_r$，使得左右两端为 $0$，中间不全为 $0$，并把 $[l,r]$ 全赋为 $0$，贡献为 $R_l+R_r$。

询问：设最大价值和为 $sum$，有多少个可行的第一次操作可以使得存在一系列操作使价值和达到 $sum$。

## Solution

显然，我们把 $S$ 划分为若干 $0/1$ 连续段，则一段内只有最大值有效，则我们就能将序列的每个连续段用一个二元组 $(type,w)$ 表示，其中 $type$ 为区间类型 $0/1$，$w$ 为区间最大值。

这样将序列简化完以后，就可以将操作表示为：找到两个类型为 $0$ 的段 $i,j$，删除 $[i,j]$ 内所有二元组，并用 $(0,\displaystyle\max_{k=i}^j w_k)$ 替换，贡献为 $w_i+w_j$。

考虑贪心策略，每次只删除一个形如 $010$ 的区间显然是不劣的，不然就可以用更多次操作使得贡献和更大。

那么容易发现，为了将序列清空且每次只能删相邻两个 $0$，操作次数是固定的，原序列的每一个 $0$ 区间的 $w_i$ **都至少被贡献过一次**，而剩下的若干个能贡献进答案的数又**总能是全局最大值**，只要找到全局最大值所在的区间并每次都用它往外扩展即可，而这样显然最优，所以第一次删的区间必然要**包含全局最大值**。

因此我们记全局最大值为 $mx$，$cnt_i$ 为区间 $i$ 的最大值个数，答案即为：

$\displaystyle \sum_{i=1}^{m-2} [type_i=0 \land \max(w_i,w_{i+1},w_{i+2})=mx]\times cnt_i\times cnt_{i+2}$

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int N=5e5+5;
char s[N];
int n,m,r[N];
struct node{int tp,x;ll cnt;}t[N];
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
		cin>>s[i];
	int mx(0),cnt(0);
	s[0]='&';
	for(int i=1;i<=n;++i){
		scanf("%d",&r[i]);
		if(s[i]!=s[i-1]){
			if(i!=1){
				if(s[i]=='#')t[++m]={0,mx,cnt};
				else t[++m]={1,mx,0}; 
			}
			mx=r[i],cnt=1;
		}
		else if(mx<r[i])mx=r[i],cnt=1;
		else if(mx==r[i])++cnt;
	}
	if(s[n]=='#')t[++m]={1,mx,0};
	else t[++m]={0,mx,cnt};
	int tx(0);
	ll ans(0);
	for(int i=1;i<=m-2;++i)
		if(t[i].tp==0)tx=max(tx,max({t[i].x,t[i+1].x,t[i+2].x}));
	for(int i=1;i<=m-2;++i)
		if(t[i].tp==0&&max({t[i].x,t[i+1].x,t[i+2].x})==tx)ans+=t[i].cnt*t[i+2].cnt;
	printf("%lld",ans);
	return 0;
}
```

::::

---

### 题解 3：题解：AT_arc211_c [ARC211C] Forest

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-12-01 15:25
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3cors5tu

![](https://cdn.luogu.com.cn/upload/image_hosting/yu5txsow.png)

感谢样例 3 送我 C 的 600 分，而不是像 CCF 那样在 NOI plus T2 题面放弱样例让我虚空思考结果害的我想假全场，我正式比赛的 rp 全转移到日常公开赛了是吧。

分析一下性质，很难不发现，砍树每次一定只砍一段连续的树才最优，且每段空地只有最大值才会用上。直接考虑如何达到最大收益，显然可以贪心地考虑，注意到每次砍一段前提下，无论从哪边砍过来，都会使得任何一段初始空地连续段有至少一次贡献，故我们应使全局最大值创造最大价值。

在简单情形下（忽略原来是树的位置的数对后续的影响），具体而言，记砍的次数为 $cnt$，包含全局最大值初始空地连续段数为 $num$，我们需让全局最大值创造出 $cnt+num-1$ 的贡献，则全局最大值每次都要创造贡献。

还要考虑样例 3 所示情形，即存在最大值所在位置原来是树。根据样例猜测既可每次利用全局最大值，亦可先把被覆盖的调出来。下证该结论正确性。如上文所述，任何一段初始空地连续段都会有至少一次贡献，而砍出被覆盖的全局最大值后两边空地产生一次贡献后就不再产生贡献，且不对其他空地最优贡献数产生影响，故与利用全局最大值等效，结论得证。

答案的具体统计是显然的，考虑符合上述要求的相邻初始空地连续段对第一步方案数的贡献是两个区间分别的区间内最大值个数相乘。

当然注意一个细节：边界的树不会被砍掉，故计算全局最大值时要屏蔽这些数。（我为了这个细节多花了 15min）

::::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,r[200010],cnt[200010],j,_max[200010],max_,ll,rr;
long long ans;
string s;
int main()
{cin>>n>>s;s=" "+s;
 bool wa=false;
 for(int i=1;i<s.size();i++)
 if(wa==false&&s[i]=='.') wa=true,ll=i;
 wa=false;
 for(int i=s.size()-1;i>=1;i--)
 if(wa==false&&s[i]=='.') wa=true,rr=i;
 for(int i=1;i<=n;i++)
 cin>>r[i];
 for(int i=ll;i<=rr;i++)
 max_=max(max_,r[i]);
 j=0;s[0]='#';
 for(int i=1;i<=n;i++)
 {if(s[i]=='.'&&s[i-1]=='#') j++;
  if(s[i]=='.')
  {if(r[i]>_max[j])
   {_max[j]=r[i];
    cnt[j]=1;
   }
   else if(r[i]==_max[j])
   cnt[j]++;
  }
 }
 j=0;bool ac=false;
 for(int i=1;i<=n;i++)
 {if(s[i]=='.'&&s[i-1]=='#')
  {j++;
   if(ac==true||_max[j]==max_)
   ans+=(long long)cnt[j-1]*cnt[j];
   if(_max[j]==max_)
   ac=true;
   else
   ac=false;
  }
  if(s[i]=='#'&&r[i]==max_) ac=true;
 }
 cout<<ans;
}

---

### 题解 4：[ARC211C] Forest

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-08 21:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6repaw2o

宝宝贪心题，场切了。

### 思路：

首先你考虑将一个极长连续段缩成一个三元点对，因为显然一个连续段我肯定选择其中最大的那个值进行操作，于是可以用 $(op, mx, cnt)$ 来表示，分别是类型，最大值，最大值数量。

你发现对于 `01010`，如果操作左右两边的 $0$，容易发现一定不比连续操作两次相邻两个 $0$ 优；于是最优解一定是操作 `010` 这样的形式。

先考虑若所有 $1$ 位置的 $a = 0$ 的弱化版，你发现一个连续段的贡献，是 $mx \times tim$，其中 $tim$ 是我选择这个连续段去合并的次数，于是考虑找到全局最大值的位置，最优解一定是每次选择这个连续段然后向旁边扩展。

那么只要一个 $0$ 中间存在全局最大值，那么第一次操作显然可以是这个 $0$ 和它前后两个 $0$ 其中一个作合并；那么贡献是 $cnt_i cnt_{i + 2}, cnt_{i - 2} cnt_i$ 这样的。

那如果 $1$ 位置的 $a$ 不一定是 $0$ 呢？考虑若全局最大值再某个 $1$ 连续段中，实际上你可以通过合并它旁边的两个 $0$ 来得到一个权值是全局最大值的全 $0$ 连续段，然后用它往两边扩展即可，这样显然也是最优解。

于是答案应该是找到 $\max(mx_i, mx_{i + 1}, mx_{i + 2}) = MX$（$MX$ 是全局 $\max$）的 $i$，且 $op_i = 0$，贡献是 $cnt_i cnt_{i + 2}$。

时间复杂度为 $O(n)$。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define ctz(x) __builtin_ctz(x)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 2e5 + 10;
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
struct Node{
    int op, l, r, mx, num;
}h[N];
int n, cnt;
int a[N];
char s[N];
inline int get(char c){
    return (c == '#');
}
int main(){
    n = read();
    scanf("%s", s + 1);
    for(int i = 1; i <= n; ++i){
        a[i] = read();
        if(i == 1)
          h[++cnt] = {get(s[i]), i, 0, 0, 0};
        else{
            if(s[i] != s[i - 1]){
                h[cnt].r = i - 1;
                h[++cnt] = {get(s[i]), i, 0, 0, 0};
            }
        }
    }
    h[cnt].r = n;
    for(int i = 1; i <= cnt; ++i){
        for(int x = h[i].l; x <= h[i].r; ++x){
            if(a[x] > h[i].mx){
                h[i].mx = a[x];
                h[i].num = 1;
            }
            else if(a[x] == h[i].mx)
              ++h[i].num;
        }
        // cerr << h[i].l << ' ' << h[i].r << ' ' << h[i].mx << ' ' << h[i].num << '\n';
    }
    int mx = 0;
    for(int i = 1; i <= cnt - 2; ++i)
      if(!h[i].op && !h[i + 2].op)
        mx = max({mx, h[i].mx, h[i + 1].mx, h[i + 2].mx});
    ll ans = 0;
    for(int i = 1; i <= cnt - 2; ++i)
      if(!h[i].op && !h[i + 2].op && max({h[i].mx, h[i + 1].mx, h[i + 2].mx}) == mx)
        ans += 1ll * h[i].num * h[i + 2].num;
    write(ans);
    return 0;
}
```

---

### 题解 5：题解：AT_arc211_c [ARC211C] Forest

- 作者：vector_returning（UID 507348）
- 发布时间：2025-12-01 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h209r1n4

考虑将所有极长的连续的同一类型的格子分别缩为一个连续段。  

首尾如果是树的话就可以忽略掉，因为反正不可能删掉，所以接下来可以假设首尾均为空段。  

首先每次操作必然恰好删除一个树段，否则可以通过将本次操作拆分为多次操作来增加贡献，也就是说每次操作必然选中相邻两个空段。  

考虑最大奖金的形式是什么。  

首先，每个空段的最大值必然会被算进总奖金一次。  

然后，每次操作结束之后相当于合并了两个空段和它们中间的那个树段，生成了一个新的空段，最大值相当于三段最大值的 max。  

除了最终产生的那个长度为 $n$ 的空段，其余所有中途产生的空段的最大值也都会被算进总奖金一次。   

那么答案将会是，每个空段的最大值的总和，加上合并过程中产生的空段的最大值总和，减去 $\max\limits_{i=1}^n r_i$。  

注意到只有合并过程中产生的空段的最大值总和不固定。  

那么贪心的考虑，能否让每次产生的空段的最大值都等于 $\max\limits_{i=1}^n r_i$ 呢？  

这显然是可以的，只需要保证选中的两个空段以及中间的树段的最大值是 $\max\limits_{i=1}^n r_i$ 就行了。  

```cpp
#include <bits/stdc++.h>
using namespace std;
#define FOR(i,a,b) for(auto i=(a);i<=(b);i++)
#define REP(i,a,b) for(auto i=(a);i>=(b);i--)
#define FORK(i,a,b,k) for(auto i=(a);i<=(b);i+=(k))
#define REPK(i,a,b,k) for(auto i=(a);i>=(b);i-=(k))
#define pb push_back
#define mkpr make_pair
typedef long long ll;
typedef pair<int,int> pii;
typedef pair<ll,ll> pll;
typedef vector<int> vi;
template<class T>
void ckmx(T& a,T b){
    a=max(a,b);
}
template<class T>
void ckmn(T& a,T b){
    a=min(a,b);
}
template<class T>
T gcd(T a,T b){
    return !b?a:gcd(b,a%b);
}
template<class T>
T lcm(T a,T b){
    return a/gcd(a,b)*b;
}
#define gc getchar()
#define eb emplace_back
#define pc putchar
#define ep empty()
#define fi first
#define se second
#define pln pc('\n');
#define islower(ch) (ch>='a'&&ch<='z')
#define isupper(ch) (ch>='A'&&ch<='Z')
#define isalpha(ch) (islower(ch)||isupper(ch))
template<class T>
void wrint(T x){
    if(x<0){
        x=-x;
        pc('-');
    }
    if(x>=10){
        wrint(x/10);
    }
    pc(x%10^48);
}
template<class T>
void wrintln(T x){
    wrint(x);
    pln
}
template<class T>
void read(T& x){
    x=0;
    int f=1;
    char ch=gc;
    while(!isdigit(ch)){
        if(ch=='-')f=-1;
        ch=gc;
    }
    while(isdigit(ch)){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=gc;
    }
    x*=f;
}
void ioopti(){
    ios::sync_with_stdio(0);
    cin.tie(0);
}
const int maxn=2e5+5;
char s[maxn];
int cost[maxn];
int n;
vector<pii> rle(){
    vector<pii> seq;
    int l=1,r=n;
    while(s[l]=='#')l++;
    while(s[r]=='#')r--;
    int lst=l;
    FOR(i,l,r){
        if(s[i]!=s[i-1]){
            if(i!=l)seq.eb(mkpr(lst,i-1));
            lst=i;
        }
    }
    if(s[r]=='.')seq.eb(lst,r);
    vector<pii> res;
    for(auto [l,r]:seq){
    //    printf("[%d,%d]\n",l,r);
        int mx=0;
        FOR(i,l,r)ckmx(mx,cost[i]);
        int cnt=0;
        FOR(i,l,r)cnt+=(mx==cost[i]);
        res.eb(mkpr(mx,cnt));
    }
    return res;
}
void solve(int id_of_test){
    scanf("%d",&n);
    scanf("%s",s+1);
    FOR(i,1,n){
        scanf("%d",&cost[i]);
    }
    auto res=rle();
    int mx=0;
    ll ans=0;
    for(auto [_mx,_cnt]:res)ckmx(mx,_mx);
    for(int i=0;i+2<res.size();i+=2){
        if(max({res[i].fi,res[i+1].fi,res[i+2].fi})==mx){
            ans+=1ll*res[i].se*res[i+2].se;
        }
    }
    printf("%lld\n",ans);
}
int main()
{
	int T;
	T=1;
	FOR(_,1,T){
		solve(_);
	}
	return 0;
}
/*
1. 对题意的理解能否和样例对的上？  
2. 每一步操作，能否和自己的想法对应上？  
3. 每一步操作的正确性是否有保证？  
4. 是否考虑到了所有的 case？特别是极限数据。
5. 变量的数据类型是否与其值域匹配？
6. 时间复杂度有保证吗？
7. 空间多少 MB？  
*/
```

---

### 题解 6：题解：AT_arc211_c [ARC211C] Forest

- 作者：WaterM（UID 943083）
- 发布时间：2026-04-26 12:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1wtv8q5l

我已急哭。注意全局 max 不能包括前后缀 `#` ban 掉的部分！注意全局 max 不能包括前后缀 `#` ban 掉的部分！注意全局 max 不能包括前后缀 `#` ban 掉的部分！

那么首先只有 `.` 连续段是有意义的。可以统计出来每个连续段的 $mx_j$ 和 $mxcnt_j$。（以 $j$ 为下标代表某个连续段）

然后每一次操作只能杀掉一个连续段的 `#`，杀多了一定劣。

那么注意到我总的贡献数是确定的，就是一共会有 $2(c-1)$ 个 $R_i$ 贡献到最大价值中，然后注意到我 $mx_j\ne allmx$ 的连续段 $j$，都最少贡献一次。其中 $allmx$ 为全局 max。

注意到第一次操作（杀掉了段 $j$ 和 $j+1$ 之间的树）合法的充要条件为，$\max(mx_j,mx_{j+1})=allmx$，或中间树段中存在 $allmx$。

第一个条件可以认为是，我推土机，带着一个 $allmx$ 往左右推，可以使得非 $allmx$ 的恰好贡献一次。

第二个条件类似。

然后时间复杂度 $O(n)$。

---

### 题解 7：题解：AT_arc211_c [ARC211C] Forest

- 作者：诗久桜月（UID 1000298）
- 发布时间：2025-12-03 18:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/826h76a9

我们容易想到对于一个 `#` 区间我们只需要取这个区间的最大值，然后对于一个 `.` 区间也是这样的，我们记录其中的最大值和最大值数量，可以想到对于包含住 `#` 区间的两个 `.` 区间合并之后会变成一个大的 `.` 区间，这个区间的贡献就是大点区间的 $\max$，一次操作是正确的当且仅当操作后的 $\max\{a_i\}$ 是全局最大值且恰好包含两个 `.` 区间和一个 `#` 区间，贡献的操作数是两个点区间的 $\max$ 的个数相乘。我们把这些加起来即可。特别注意全局最大值是不能取到最左和最右两个不能取到的 `#` 区间的。

---

### 题解 8：题解：AT_arc211_c [ARC211C] Forest

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-06-15 21:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y9lfj7os

定义 `#` 为 $1$，`.` 为 $0$。\
首先观察到极长的一段 $0$ 或 $1$ 中只有 $r$ 值最大的几个才有可能被选中。极长的 $1$ 段在串首和串位没有作用，可以直接删掉。\
根据上述信息，可以将字符串抽象成 $01010101\dots 0$ 的串，每个 $0$、$1$ 记录极大串的 $01$ 属性、最大 $r$ 值，最大 $r$ 值的个数。\
选择操作就是选择两个 $0$，然后将他们的最大 $r$ 值相加贡献给答案，最后删除这一整个区间，原位放一个 $0$ 进去，这个 $0$ 的最大 $r$ 值位整个区间的最大 $r$ 值。\
然后发现只有 $010$ 这样选择才是有可能最优的，但凡一次去掉的 $1$ 的个数 $\ge2$，那么一定劣，证明简单，略。\
最后注意到每个 $0$ 都要被选择，考虑最终给价值的贡献，是每个 $0$ 串和与它配对的 $0$ 串。\
既然前面是定值，那么考虑最大化它配对的 $0$ 串的最大 $r$ 值，那么从含有最大 $r$ 值的 $010$ 段开始选择，那么“与它配对的 $0$ 串”全部被最大化了。\
到此就很显然了，遍历每个 $010$ 串，然后计数即可。\
答案可能爆 `int`，要开 `long long`。

```cpp
#include<bits/stdc++.h>
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
#define int long long
using namespace std;
const int N=2e5;
int n,a[N+1],ans;
int cnt[N+1],val[N+1],tot,mx;
char s[N+5];
signed main(){
	scanf("%lld%s",&n,s+1);
	F(i,1,n)scanf("%lld",&a[i]);
	F(i,1,n){
		int j=i,c=s[i],m=a[i],ccnt=1;
		if(tot==0&&s[i]=='#')continue;
		while(j<n&&c==s[j+1]){
			if(a[++j]==m)ccnt++;
			if(a[j]>m)m=a[j],ccnt=1;
		}
		if(j==n&&c=='#')break;
		cnt[++tot]=ccnt,val[tot]=m,mx=max(mx,m),i=j;
	}
	for(int i=1;i<=tot-2;i+=2){
		if(max({val[i],val[i+1],val[i+2]})==mx){
			ans+=cnt[i]*cnt[i+2];
		}
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 9：关联板块：最优化 -> 观察方案的组成

- 作者：GY程袁浩（UID 566363）
- 发布时间：2025-12-03 08:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bfih6s9k

观察方案的组成。这里的方案可以是最终方案的任何一个超集。

对于一个连续段，必然选择值最大的那几个数。

首先，最容易观察到的，不会有选择使得两个选的点之间存在两个或者以上的树极长连续段。因为这样我们必然可以从两个树极长连续段的中间空地极长连续段选择原来左边的端点，再选右边的端点。由于 $r_{i}>0$，因此，价值会变大（多选了中间一个）。

因此得到推论：每个极长空地会被选择一次。

然后观察最后价值的组成，我们每次砍掉树之后，中间的树段就会变为可选择的，两个连续段也进行合并。这时候变为一个子问题，这时候，中间的树段根据上述结论必然会被选择一次。

于是就这么做，直到最后将所有树删除之后，不足以构成一个子问题，而最后一步是整体的最大值。

因此，可以将最大值描述成这样，一开始所有空段的最大值 $+$ 后续砍树的两个空段和树段的最大值的和 $-$ 全局最大值。

根据贪心，我们能够让第二部分每次都取全局最大值。因此，只需要统计，有多少个第一次选择能够使得两个空段和树段的最大值为全局最大值即可。

注意不要把开头和结尾的树段也算上了，它们取不到。

[通过代码](https://atcoder.jp/contests/arc211/submissions/71405569)。

---

