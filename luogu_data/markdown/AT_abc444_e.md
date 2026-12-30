# AT_abc444_e [ABC444E] Sparse Range

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 树状数组, 双指针 two-pointer, STL
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc444_e

## 题目描述

给你一个长度为 $N$ 的整数序列 $A_1,\dots,A_N$ 和一个正整数 $D$。

求满足以下两个条件的整数对 $(L,R)$ 的个数：

- $1 \leq L \leq R \leq N$。
- $A_L,A_{L+1},\dots,A_R$ 中任意两个元素的差至少为 $D$。
    - 即对任意 $L \leq i < j \leq R$ 的整数对 $(i,j)$ 都满足 $|A_i-A_j|\geq D$。

## 输入格式

输入内容由标准输入法提供，格式如下

>$N$ $D$  
$A_1$ $\dots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5 3
3 1 4 1 5
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
9 1
1 2 3 4 5 6 7 8 9
```

### 样例输出 #2

```text
45
```

### 样例输入 #3

```text
6 1000000000
123456789 234567891 987654321 321987654 1000000000 1
```

### 样例输出 #3

```text
6
```

## 提示

#### 样例解释 #1
$(1,1),(2,2),(3,3),(4,4),(5,5),(2,3),(3,4),(4,5)$ 八对满足条件。
#### 数据范围
- $2\leq N \leq 4\times 10^5$
- $1 \leq A_i \leq 10^9$
- $1 \leq D \leq 10^9$

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：AT_abc444_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-02-10 14:18
- 点赞：30
- 原文链接：https://www.luogu.com.cn/article/t0fjn9da

双指针大法好，耶。

---

注意到若区间 $[l,r]$ 满足条件，那么区间 $[l+1,r],[l,r-1]$ 肯定也满足条件；若区间 $[l,r]$ 不满足条件，那么区间 $[l-1,r],[l,r+1]$ 肯定也不满足条件。这种单调性质启发我们用双指针解决问题。

升序枚举右端点 $r$ 并考虑将其插入区间，找到第一个满足条件的左端点 $l$。双指针，不断让 $l$ 向 $r$ 靠近，只要现在的区间情况插入 $r$ 无法合法，就删除 $l$ 并让 $l \gets l+1$。最终得到第一个能使 $r$ 合法的 $l$ 后跳出循环，针对这个 $r$ 累加 $r-l+1$ 种左端点，即多了 $r-l+1$ 种不同的区间。

思路没毛病，但是有一个问题，如何判断当前的区间情况插入 $r$ 是不合法的呢？可以用 `set` 维护，但是数列中可能有重复元素，因此改用 `multiset`。只要在 `multiset` 内第一个不大于 $a_r$ 的值 $val_0 > a_r-D$，或者第一个不小于 $a_r$ 的值 $val_1 < a_r + D$，当前的状态对于新增下标 $r$ 就肯定不合法。

判断的时候，因为总是要处理边界情况，做两次二分有些麻烦还容易出错，这里提供一种另外的方案：你只需要判断 `multiset` 内第一个不小于 $a_r - D +1$ 的值 $val_2$ 与 $a_r + D - 1$ 的大小关系——即，若 $val_2 > a_r + D - 1$，那么 $r$ 合法，否则不合法。这样可以使代码看起来更简洁。

于是这道题就结束啦。噢对了，记得要开 `long long` 喔！

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 4e5+5;
LL n,D,a[N],Ans;
multiset<LL> st;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),D=read();
    for(int i=1;i<=n;i++)a[i]=read();
    for(int l=1,r=1;r<=n;r++){
        while(!st.empty()){
            auto it=st.lower_bound(a[r]-D+1);
            if(it==st.end()||(*it)>a[r]+D-1)break;
            st.erase(st.find(a[l]));l++;
        }st.insert(a[r]),Ans+=r-l+1;
    }cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：Sonetto37（UID 2055026）
- 发布时间：2026-02-10 13:52
- 点赞：20
- 原文链接：https://www.luogu.com.cn/article/3aknnfbp

## 分析性质

1. 我们发现 $l$ 从后往前枚举 $r$ 是单调不递增的，所以我们可以进行双指针。
2. 我们发现满足题目条件的充要条件是任意两个 $[a_i-d+1,a_i+d-1]$ 区间是不相交的，其中 $i$ 在区间 $[l,r]$ 中，所以我们可以使用线段树进行维护。

## 其他问题

记得离散化。

## Code

所以代码如下：

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 4e5+10;
const int inf = 2e9;

int n, a[N], d;
int b[N], c[N];
int p[N], q[N];

int sum[4*N];

void doChange(int k, int l, int r, int x, int dx) {
	if (r < x || x < l) return ;
	if (l == r) {
		sum[k] += dx;
		return ;
	}
	int mid = (l + r) >> 1;
	doChange(k*2, l, mid, x, dx);
	doChange(k*2+1, mid+1, r, x, dx);
	sum[k] = sum[k*2]+sum[k*2+1];
}

int doQuery(int k, int l, int r, int x, int y) {
	if (r < x || y < l) return 0;
	if (x <= l && r <= y) return sum[k];
	int mid = (l + r) >> 1;
	return doQuery(k*2, l, mid, x, y) + doQuery(k*2+1, mid+1, r, x, y);
}

signed main() {
	cin >> n >> d;
	for (int i = 1;i<= n;i++) {
		cin >> a[i], b[i] = a[i];
	}
	sort(b+1, b+n+1);
  // 进行离散化
	int m = unique(b+1, b+n+1)-b-1;
	for (int i = 1;i<= n;i++) {
		c[i] = lower_bound(b+1, b+m+1, a[i])-b;
	} 
	for (int i = 1;i<= n;i++) {
		int l = a[i]-d+1, r = a[i]+d-1;
		l = lower_bound(b+1, b+m+1, l)-b, r = upper_bound(b+1, b+m+1, r)-b-1;
		if (r < l) r = l;
		p[i] = l, q[i] = r;
	}
	int ans = 0;
	int l = n, r = n;
	while (l >= 1) {
		while (r - 1 >= l && doQuery(1, 1, n, p[l], q[l]) >= 1) { // 判断不合法
			doChange(1, 1, n, c[r], -1);
			r--;
		}
		doChange(1, 1, n, c[l], 1);
		ans += (r-l+1);
		l--;
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 3：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：Damon77（UID 981592）
- 发布时间：2026-02-10 09:18
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/yrv91o66

# 题目大意

有一个由 $n$ 个数组成的序列，每一项为 $a_i$，问有多少个连续区间满足其中任意两项的差都大于等于 $D$。

# 解题思路

:::info[满足条件区间的性质]
如果一个区间满足条件，那么这个区间包含的区间也一定满足条件。

这启示我们用双指针或者二分解决，右端点每次向右后，使得区间左端点最小，用加法省去枚举左端点。
:::

:::info[扩展区间的条件]
观察到如果原本的区间满足条件，那么当前新加入的 $a_i$ 只要满足与原本区间的前驱和后继之差大于等于 $D$，就能直接扩展。

这是因为如果 $a_i$ 与原本区间里的前去后继之差一定是最小的，如果最小的差都大于等于 $D$，其他更大的差也一定满足。
:::

:::info[无法扩展]
这种情况就需要右移左端点，直到可以扩展为止，因为区间左端点是连续的，所以不会出现漏下区间的情况。
:::

:::info[维护能否扩展区间]
只需要找到一个可以查找一个数的前驱后继的数据结构即可。

~~这不就是平衡树吗~~，可以用 mulitset、set、平衡树、线段树等权值数据结构解决。

我用的平衡树，但是平衡树码量太大，可以使用 pbds 中的平衡树。

注意 pbds 中的平衡树会自动去重，所以需要使用类似加密的操作。

具体使用方法可以看[这篇文章](https://www.luogu.com.cn/article/fy2h5lpz)，里面有详细讲解。
:::

# 代码

```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
//extc++.h导入pbds平衡树
using namespace std;
using namespace __gnu_pbds;
#define ll long long
#define ls p<<1
#define rs p<<1|1
#define pb push_back

const ll N=4e5+10;
const ll M=2e3+10;
const ll inf=1e12;
const ll mod=1e9+7;

inline ll lowbit(ll x){
    return x&(-x);
}
tree<ll,null_type,less<ll>,rb_tree_tag,tree_order_statistics_node_update> tr;
ll n,d;
ll a[N];
inline ll jia(ll x,ll y){
    return (x<<20)+y;
}
inline ll jie(ll x){
    return (x>>20);
}
inline bool check(ll od,ll x,ll y){//判断当前能否需要继续右移左端点来保证扩展可行
    if(tr.size()==1) return 0;
    if(od==1){
        if(jie(*tr.find_by_order(od))-a[y+1]>=d){
            return 0;
        }
        else return 1;
    }
    else if(od==tr.size()){
        if(-jie(*tr.find_by_order(od-2))+a[y+1]>=d){
            return 0;
        }
        else{
            return 1;
        }
    }
    else{
        if(jie(*tr.find_by_order(od))-a[y+1]>=d&&-jie(*tr.find_by_order(od-2))+a[y+1]>=d){
            return 0;
        }
        else{
            return 1;
        }
    }
}
int main(){
    //ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>d;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    ll x=1,y=0;
    ll ans=0;
    while(1){
        if(y==n){
            break;
        }
        tr.insert(jia(a[y+1],y+1));//扩展右端点
        ll od=tr.order_of_key(jia(a[y+1],y+1))+1;
        while(check(od,x,y)){//右移左端点直到满足条件。
            tr.erase(jia(a[x],x));
            x++;
            od=tr.order_of_key(jia(a[y+1],y+1))+1;
            
        }
        
        y++;
        ans+=(y-x+1);//加上所有可能的左端点对答案产生的贡献
    }
    cout<<ans<<"\n";
    return 0;
} 
```

---

### 题解 4：题解：AT_abc444_e [ABC444E] Sparse Range / [SNOW] - 35

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-02-10 10:03
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dv415lwk

考察你是不是数据结构学傻了。

---

对于每一个 $L$ 都有一个最大的 $R$ 且合法性在 $L$ 右侧具有单调性。

然后显然又注意到对于每一个 $L$ 其对应的 $R$ 也具有单调性。

这启示我们双指针扫一遍过去，用 `set` 判断是否满足条件。

端点确定了合法的对也可以算了，于是 $O(n\log n)$ 做完了。

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x&(-x)
#define mod 998244353
#define int long long
using namespace std;
int a[400005];
void solve(){
    int n,d;
    cin>>n>>d;
    for(int i=1;i<=n;i++)
    cin>>a[i];
    int ans=0;
    multiset<int>st;
    for(int l=1,r=0;l<=n;){
        while(r<n){
            bool chk=0;
            auto t=st.lower_bound(a[r+1]);
            if(t!=st.end()&&abs(*t-a[r+1])<d)break;
            if(t!=st.begin()){
                t--;
                if(abs(*t-a[r+1])<d)break;
            }
            r++;
            st.insert(a[r]);
        }
        ans+=r-l+1;
        auto t=st.lower_bound(a[l]);
        st.erase(t);
        l++;
    }
    cout<<ans;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
//「没关系，反正我也闲著没事。而且——」

//「……？」

//「我也没有冷漠到听了那种故事，还能坐视不管。」
```

---

### 题解 5：AT_abc444_e题解

- 作者：wujiawei36（UID 945494）
- 发布时间：2026-02-07 22:40
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nj6cmc3q

[题目传送门](https://www.luogu.com.cn/problem/AT_abc444_e)

#### 题意简述

求出有多少个子区间，其中任意两个数的差的绝对值都不小于 $D$。

#### 思路

注意到当区间 $[L,R]$ 满足条件，则区间 $[L+1,R]$ 与区间 $[L,R-1]$ 均满足条件，符合双指针的性质。

因此考虑使用双指针维护区间，set 维护差值绝对值是否不小于 $D$。

#### Code

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define allof(o) (o).begin(),(o).end()
#define lowbit(x) ((x)&(-(x)))
using namespace std;
long long ans=0;
int a[400005];
set<int> s;
int n,d;
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>d;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int l=1,r=0;l<=n;l++)
	{
		while(r<n)
		{
			if(s.empty())s.insert(a[++r]);
			else
			{
				int flag=1;
				auto p2=s.lower_bound(a[r+1]);
				if(p2!=s.end()&&*p2-a[r+1]<d)
					flag=0;
				if(p2!=s.begin())
				{
					if(a[r+1]-(*--p2)<d)
						flag=0;
				}
				if(flag)s.insert(a[++r]);
				else break;
			}
		}
		ans+=r-l+1;
		s.erase(a[l]);
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：angsaide（UID 1837536）
- 发布时间：2026-02-10 08:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vttd226c

# E 题题解

题面：给定长度为 $N$ 的数组 $A$ 和正整数 $D$,统计满足以下条件的区间 $[L,R]$ 的数量。

1. $1 \le L \le R \le N$。
2. 区间内任意两个元素差值 $\ge d$。

思路：注意到 $N \le 4 \times 10^5$，暴力枚举 $O(n^2)$ 显然超时，考虑优化。因为是找区间，所以采用双指针。如果一个区间合法，那么记该区间的左端点为 $l$ 和右端点为 $r$。则有区间 $[l',r],l' \ge l$ 也为合法区间,区间 $[l,r]$ 的答案贡献为 $r-l+1$。

但是，我们发现了一个困难的问题，对于一个新添加 $a_k$，我们怎么去调整指针使得我们的区间再次合法呢？**不难发现**，记新区间 $[l,k]$ 中的 $a_k$ 的前驱为 $pre_k$，后继为 $nex_k$。若 $|a_k-pre_k| \ge d$ 且 $|a_k-nex_k| \ge d$，则该区间就合法了。这时，问题就被转化成求 $a_k$ 的前驱和后继，当然方法有很多，比如 set 自带的 lower_bound 和 prev，再比如 splay 或 treap 等。~~不过后者显然是大炮打蚊子~~。

对于左端点 $l$，我们求 $a_r$ 的前驱和后继，如果两者对 $a_r$ 作差均 $\ge d$，我们就停止操作，将答案加上 $l-r+1$，并插入 $a_r$。**否则**，我们删除 $a_l$，让左端点 $l$ 向右移一位，重复上面操作，直至符合条件。

如下是**调整左端点 $l$ 使区间再次合法**的代码，也是最重要的部分。

```cpp
while(l<=r&&!s.empty()) 
		{
            auto it=s.lower_bound(a[r]);
            bool ok=true;
            if(it!=s.end()&&*it-a[r]<d) ok=false;
            if(it!=s.begin()&&a[r]-*prev(it)<d) ok=false;
            if(ok) break;
            s.erase(a[l]);
            l++;
        }
```

AC 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,d,l,a[500000];
ll ans;
set<int> s;
int main() {

    cin>>n>>d;
    for(int i=1;i<=n;i++) 
	{
        cin>>a[i];
    }
    ans=0;
    l=1;
    for(int r=1;r<=n;r++) 
	{
        while(l<=r&&!s.empty()) 
		{
            auto it=s.lower_bound(a[r]);
            bool ok=true;
            if(it!=s.end()&&*it-a[r]<d) ok=false;
            if(it!=s.begin()&&a[r]-*prev(it)<d) ok=false;
            if(ok) break;
            s.erase(a[l]);
            l++;
        }
        s.insert(a[r]);
        ans+=r-l+1;
    }
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 7：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：recloud（UID 1268457）
- 发布时间：2026-02-10 07:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/n4maja08

六发罚时，燃尽了。

## 题意：

给出一个序列，和一个常数 $D$。

计数有多少点对 $(L,R)$ 满足：\
$\forall (l,r)\in[L,R],|A_l-A_r|\ge D$。

## 转化：

固定左端点，考虑右端点最远可以选到哪里。

如果从右向左依次维护最远，发现右边界要么是第一个与自己矛盾的数，要么是包含了一段矛盾的区间。

由于从左向右，所以当我们遇见一个矛盾的区间右端点时，一定会将其覆盖完。

所以维护向右最近矛盾点与最小矛盾区间右端点即可。

## 代码：

写的很丑陋，只想到权值线段树了。

```
/*
雲璃猫猫が好きです
すべての生命よ,歌のように輝いています
截剣式、斬、断、破です!
*/
#include<bits/stdc++.h>
#include<bits/extc++.h>
#define int long long
#define INF 1e18
#define lb long double
#define rep(i,l,r,k) for(int i=(l);i<=(r);i+=(k))
#define dep(i,r,l,k) for(int i=(r);i>=(l);i-=(k))
#define tep(ch,cr) for(auto ch:cr)
#define mk make_pair
#define me(a,b) memset(a,b,sizeof(a))
#define pb push_back
#define pr putchar
#define fi first
#define se second
#define wl while
#define debug puts("____________________________________________________________________________")
#define ce continue
#define bk break
#define sr sort
using namespace std;
random_device rd;
unsigned int seed=rd();
mt19937 Rand(seed);
typedef pair<int,int> pii;
const int M=4e5+110,mod=1e9+7,Mod=998244353;
__gnu_pbds::gp_hash_table<string,int>ml;
inline int read(){int sum=0,k=1;char c=getchar();
	while(c>'9'||c<'0'){if(c=='-')k=-1;c=getchar();
	}while(c>='0'&&c<='9'){sum=sum*10+c-48;c=getchar();
	}return sum*k;                                                                                                                                                                                                                   
}inline void wr(int x){if(x<0) putchar('-'),x=-x;
	if(x>9) wr(x/10);return void(putchar(x%10+'0'));}

int n,d,a[M],cnt;
struct Node{
	int l,r;
	int lz,rz;
	int sum,pos;
}t[M*40];
inline void upt(int id,int pos,int val){
	//动态开点
	if(t[id].l==t[id].r) return t[id].pos=pos,void();
	int Mid=(t[id].l+t[id].r)>>1;
	if(Mid>=val){
		if(!t[id].lz){
			//新建结点
			t[id].lz=++cnt;
			t[cnt].l=t[id].l;
			t[cnt].r=Mid;
			t[cnt].pos=INF;
		}
		upt(t[id].lz,pos,val);
	}else{
		if(!t[id].rz){
			//新建结点
			t[id].rz=++cnt;
			t[cnt].l=Mid+1;
			t[cnt].r=t[id].r;
			t[cnt].pos=INF;
		}
		upt(t[id].rz,pos,val);
	}
	t[id].pos=INF;
	if(t[id].lz) t[id].pos=min(t[t[id].lz].pos,t[id].pos);
	if(t[id].rz) t[id].pos=min(t[t[id].rz].pos,t[id].pos);
}
inline int ask(int id,int l,int r){
	//查询值域范围内最小的pos,即是离自己最近的矛盾点
	if(r<t[id].l||t[id].r<l) return INF;
	if(t[id].pos==INF) return INF;
	if(t[id].l>=l&&t[id].r<=r) return t[id].pos;
	int Mid=(t[id].l+t[id].r)>>1,res=INF;
	if(Mid>=l&&t[id].lz) res=min(res,ask(t[id].lz,l,r));
	if(Mid<r&&t[id].rz) res=min(res,ask(t[id].rz,l,r));
	return res;
}
int mi=INF,ans;
inline void work(){
	ans=n=read();d=read();
	rep(i,1,n,1) a[i]=read();
	//初始化
	t[++cnt].l=1,t[cnt].r=(int)1e9;t[1].pos=INF;
	dep(i,n,1,1){
		//矛盾点的范围
		int L=a[i]-d+1,R=a[i]+d-1;
		//最近的位置
		int p1=ask(1,L,R);
		//比较
		int lim=min(mi,p1)-1;
		lim=min(lim,n);
		if(lim>=i) ans+=lim-i;   
		mi=min(mi,p1);
		//最近右端点
		upt(1,i,a[i]);
	}
	wr(ans),pr(10);
}
inline void test(int T){wl(T--) work();}

signed main(){
	test(1);
	return 0;
}
/*

*/
```

## 坑点

每个数自己和自己也算点对，因为找不到第二个点与它差值为 $D$。

---

### 题解 8：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：mystic_clouds（UID 1435010）
- 发布时间：2025-08-10 13:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ifulwv9t

不难发现：**对于固定的右边界 $r$，存在最小的左边界 $l$，使得区间 $[l,r]$ 满足条件。**

只需用滑动窗口维护以 $r$ 为右边界的最大合法区间 $[l,r]$ 即可。
:::success[AC Code]
```cpp line-numbers
#include<bits/stdc++.h>
#define ull unsigned long long
#define ll long long
using namespace std;
ll n,d,ans,a[400010];
multiset<ll>s;
class cla
{

};
struct str
{

};
namespace funtion
{
	void FSIO()
	{
		ios::sync_with_stdio(0);
		cin.tie(0);
		cout.tie(0);
		return;
	}
	void input()
	{
		cin>>n>>d;
		for(int i=1;i<=n;i++)
		{
			cin>>a[i];
		}
	}
	void solve()
	{
		ll l=1;//左边界 
		for(ll r=1;r<=n;r++)//枚举右边界 
		{
			s.insert(a[r]);
			auto it=s.find(a[r]);
			bool flag=0;
			if(it!=s.begin())
			{
				auto k=it;
				k--;
				if(a[r]-*k<d)//冲突
				{
					flag=1;
				}
			}
			auto g=it;
			g++;
			if(g!=s.end()&&*g-a[r]<d)//冲突
			{
				flag=1;
			}
			while(flag)//调整区间 
			{
				s.erase(s.find(a[l]));
				l++;
				it=s.find(a[r]);//重新检查
				flag=0;
				if(it!=s.begin())
				{
					auto k=it;
					k--;
					if(a[r]-*k<d)
					{
						flag=1;
					}
				}
				g=it;
				++g;
				if(g!=s.end()&&*g-a[r]<d)
				{
					flag=1;
				}
			}
			ans+=r-l+1;//累加
		}
		cout<<ans;
	}
};
using namespace funtion;
int main()
{
	FSIO();
	input();
	solve();
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：tuntunQwQ（UID 1360328）
- 发布时间：2026-02-07 22:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/toh4jw0n

考虑枚举区间的左端点 $l$。

对于一个 $l$，若区间 $[l,x]$ 不满足要求，则合法的 $r$ 一定都小于 $x$，所以对于一个 $l$，满足条件的 $r$ 一定是从 $l$ 到某个位置的连续一段。

设对于一个 $l$，最大的合法的 $r$ 是 $r'$，则对于 $l+1$，其最大的合法的 $r$ 一定不小于 $r'$，因为 $[l,r']$ 合法，$[l+1,r']$ 就相当于在一个合法的区间里删去了一个数，必然同样合法。

那么我们就可以双指针求一个 $l$ 的最大的合法的 $r$。

建立一个 set 维护当前合法区间内的所有数，每次尝试加入 $a_r$ 时查询 set 里它的前驱和后继，若合法就插入进来，否则将 $r-l$ 累计入答案，再删除 $a_l$，移动 $l$ 指针。

代码如下，可供参考：

```cpp
#include<bits/stdc++.h> 
#define int long long
using namespace std;
const int N=4e5+10;
int n,d,a[N],r=1,ans;
set<int> st;
signed main(){
    cin>>n>>d;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int l=1;l<=n;l++){
    	while(r<=n){
	    	if(!st.empty()){
	    		auto it=st.lower_bound(a[r]);
	    		int rx=2e9+7,lx=-2e9-7;
	    		if(it!=st.end())rx=*it;
	    		if(it!=st.begin()){it--;lx=*it;}
	    		if(a[r]-lx<d||rx-a[r]<d)break;
			}	
			st.insert(a[r]);
			r++;
		}
    	ans+=r-l;
    	st.erase(a[l]);
	}
	cout<<ans;
    return 0;
}
```

---

### 题解 10：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：recogni_tion（UID 1527546）
- 发布时间：2026-02-10 10:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lvr2a94f

~~建议评蓝，因为用了平衡树。~~

我们注意到一个关键性质：如果 $l$ 到 $r$ 区间满足条件，则 $l+1$ 到 $r$ 区间一定满足条件。

证明容易，因为实际上一个区间是否满足条件可以转成该区间从小到大排序后相邻两个数的差的最小值是否大于等于 $D$，这不难理解；干掉一个数后，每两数间的间距一定要么不变，要么变大，最小值不可能下降，也就一定符合条件。

于是我们可以双指针，每次向右移动左指针，直到合法；此时两指针间的距离就是新出现的合法区间个数（右端点为 $r$，左端点为区间中任意一处，一定不重不漏）。那么问题就变成了判断该区间是否合法（实际上判断的是如果加入右端点的值，原来的区间是否还合法）。

单个点是合法的，毋庸置疑。我们发现能使其不合法的一定是距离其最近的点与它的值的差。也就是最小的大于等于它的以及最大的小于等于它的数。那么我们就需要维护一个数据结构，要求可重，能插入一个数，删除一个数，求一个数的前驱与后继。你会发现这些操作都属于[普通平衡树](https://www.luogu.com.cn/problem/P3369)的操作，所以平衡树可以完成，所以这个题的做法一定是……multiset 啦，不然勒。

所以用 multiset 维护这一切即可。

:::warning[注意]{open}
1. 有可能会出现集合中没有比该值小的或比该值大的，为避免一些奇妙的越界访问，需要往 multiset 里加入一个极大值和一个极小值作为守门员。
2. multiset 直接删会把所有值相同的都删掉！要删记得先找再删！具体看代码（我估计大部分人都知道了）。
3. 在左指针右移时先不要把右指针对应的数加进去，不然它会找到自己，然后永远不合法。
:::

[代码](https://www.luogu.me/paste/zc1qe10t)

时间复杂度 $\mathcal O(n \log n)$，不难分析。

如果你不会 multiset，可以看[这](https://blog.csdn.net/sodacoco/article/details/84798621)现学。

最后，萌新第一次写，求过。

---

### 题解 11：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：Your_Name（UID 681229）
- 发布时间：2026-02-10 08:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3ot35xld

### 题解
给大家推荐一个无脑的方法。

每个位置记录他左边最靠近他的，不满足（差小于 $D$）的位置，这个直接线段树在线做完。

然后，我们记刚刚求出来的东西为 $pos_i$，那么当我们确定一个右端点时，只要找到最左边的 $L$ 满足 $\forall i \in [L,R]$ 满足 $pos_i<L$。那么左端点是 $[L,R]$ 的所有区间就是满足条件的，直接加上即可。这一步可以用二分加线段树双 $\log$ 求出。

### AC_Code
```cpp
/*

01010101  01010  10101     010101  01010101  0      1        1
1           1     0    0  1         1           1       0   0
01010101    0     10101     010101  01010101  0        1 1
1            1     01         1         1         1          0    
0              0     1 01     0         0         0         1
1          10101  0  0101 101010  1         1010101   0

*/

#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N=4e5+10,lim=2e9;

int n,m,rt,a[N],pre[N];

struct Segment_tree{
    
    #define ls(x) tr[x].son[0]
    #define rs(x) tr[x].son[1]
    #define maxn(x) tr[x].maxn

    int tot;

    struct node{
        int son[2],maxn;
    }tr[N*100];

    inline void renew(){
        for(int i(1);i<=n;++i){
            ls(i)=rs(i)=maxn(i)=0;
        }
    }

    inline int create(){
        return ++tot;
    }

    inline void pushup(int p){
        maxn(p)=max(maxn(ls(p)),maxn(rs(p)));
    }

    inline void modify(int &p,int pl,int pr,int pos,int k){
        if(!p){
            p=create();
        }
        if(pl==pr){
            maxn(p)=k;
            return;
        }
        int mid=pl+pr>>1;
        if(pos<=mid){
            modify(ls(p),pl,mid,pos,k);
        }
        else{
            modify(rs(p),mid+1,pr,pos,k);
        }
        pushup(p);
    }

    inline int query(int p,int pl,int pr,int l,int r){
        if((l<=pl&&r>=pr)||maxn(p)==0){
            return maxn(p);
        }
        int mid=pl+pr>>1;
        if(r<=mid){
            return query(ls(p),pl,mid,l,r);
        }
        if(l>mid){
            return query(rs(p),mid+1,pr,l,r);
        }
        return max(query(ls(p),pl,mid,l,r),query(rs(p),mid+1,pr,l,r));
    }

    #undef ls
    #undef rs
    #undef maxn

}seg;

inline void sol(){
    int ans=0;
    cin>>n>>m;
    seg.renew();
    for(int i(1);i<=n;++i){
        cin>>a[i];
        pre[i]=seg.query(rt,-lim,lim,a[i]-m+1,a[i]+m-1);
        seg.modify(rt,-lim,lim,a[i],i);
    }
    seg.renew();
    rt=0;
    for(int i(1);i<=n;++i){
        seg.modify(rt,1,n,i,pre[i]);
    }
    for(int i(1);i<=n;++i){
        int l=1,r=i,s=i;
        while(l<=r){
            int mid=l+r>>1;
            if(seg.query(rt,1,n,mid,i)<mid){
                s=mid;
                r=mid-1;
            }
            else{
                l=mid+1;
            }
        }
        ans+=i-s+1;
    }
    cout<<ans;
    return;
}

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    sol();
    return 0;
}
```

_完结撒花。_

---

### 题解 12：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-02-08 11:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ysqchsmy

不难发现如果一个区间合法，那么它的所有子区间都合法，故可以使用双指针对于每个右端点 $r$ 求出能使 $[l,r]$ 合法的最小 $l$，则以 $r$ 为右端点的合法区间数量即为 $r-l+1$。由于可能有重复数字，故需要使用 `multiset` 维护当前区间内的数字。

具体地，初始时令 $l=1$，并从 $1$ 到 $n$ 枚举 $r$，每次将 $A_r$ 插入 `multiset` 中。显然若插入 $A_r$ 前合法但插入 $A_r$ 后变为不合法，那么一定有一个除了 $A_r$ 之外的元素 $A_i$ 使得 $|A_i-A_r|<D$（即 $A_r$ 一定“参与了破坏合法性”），所以插入后只需检查：

- `multiset` 内与 $A_r$ 相等的元素数量是否大于 $1$，若大于 $1$ 则显然不合法；
- `multiset` 内小于 $A_r$ 的最大元素与 $A_r$ 的差距；
- `multiset` 内大于 $A_r$ 的最小元素与 $A_r$ 的差距。

若不合法，则将 $A_l$ 从 `multiset` 中删去，并将 $l$ 加一，重复直到区间 $[l,r]$ 合法为止（同样只需检查“$A_r$ 周围的数”）。然后将答案加上 $r-l+1$。

[Submission](https://atcoder.jp/contests/abc444/submissions/73120266) & Code：

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int inf=0x3f3f3f3f, N=400005;
int n,d,a[N],ans=0;
multiset<int>s;
int query(int x)
{
    if(s.count(x)>1)
    {
        return 0;
    }
    int ret=inf;
    auto it=s.lower_bound(x);
    if(next(it)!=s.end())
    {
        ret=min(ret,*next(it)-x);
    }
    if(it!=s.begin())
    {
        ret=min(ret,x-*prev(it));
    }
    return ret;
}
signed main()
{
    cin>>n>>d;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
    }
    for(int l=1,r=1;r<=n;r++)
    {
        s.insert(a[r]);
        while(query(a[r])<d)
        {
            s.erase(s.lower_bound(a[l++]));
        }
        ans+=r-l+1;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 13：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：Small_Label_First（UID 1643834）
- 发布时间：2026-02-10 14:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/07pi0p8e

~~赛事 C 读错题了，导致 E 没看……~~

一看是 $1$ 到 $n$ 的区间，寻找合法区间 $(i,j)$ 的个数，考虑双指针维护单调队列（建议使用 set ）。

当我们要插入元素 $a_i$ 时，若存在 $j$，使得 $l\le j\le i,a_i-d+1\le a_j \le a_i+d-1$，则删除队首元素，即 `l++`，重复操作直至不满足条件。最后向队尾加入 $a_i$，每次答案累加单调队列的元素个数即可。

::::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
long long n, d, a[400005], o = 1, da;
set<long long> st;
int main(){
	scanf("%lld %lld", &n, &d);
	for(int i = 1;i<=n;i++){
		scanf("%lld", &a[i]);
	}
	for(int i = 1;i<=n;i++){
		while(1){
			set<long long>::iterator it = st.lower_bound(a[i] - d + 1);
			if(it!=st.end()&&*it<=a[i] + d - 1){
				st.erase(a[o++]);
			}else{
				break;
			}
		}
		st.insert(a[i]);
		da += st.size();
	}
	printf("%lld", da);
	return 0;
}
```
::::
不开____ ____见祖宗。

---

### 题解 14：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：long__long（UID 1164409）
- 发布时间：2026-02-10 11:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rgvh9hs6

萌新第一次打 ABC，来写个题解。

注意到如果一个区间满足条件，另一个区间被这个区间包含，那么它一定满足条件；一个区间不满足条件，另一个区间包含它，那么它一定不满足条件。因此我们就可以用双指针。

然后我们其实就需要维护一个支持插入、删除、查询前驱和后继的数据结构，那当然是~~平衡树~~ set！

然后就做完了。注意我们不需要 multiset，因为有元素相同时肯定是不满足条件的。

下面是代码（注意要开 long long）：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 400010
#define int long long
int n,d,a[N],ans;
set<int>se,fse;
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n>>d;
    for(int i=1;i<=n;i++)cin>>a[i];
    int j=1;
    se.insert(4e18);
    fse.insert(4e18);
    for(int i=1;i<=n;i++){
    	while(*se.lower_bound(a[j])>=a[j]+d&&*fse.lower_bound(-a[j])>=-a[j]+d&&j<=n){
    		se.insert(a[j]);
    		fse.insert(-a[j]);
    		j++;
  		}
  		ans+=j-i;
  		se.erase(a[i]);
  		fse.erase(-a[i]);
  	}
  	cout<<ans;
    return 0;
}
```

---

### 题解 15：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-02-10 07:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/elto4pyr

双指针。

枚举左指针 $l$，确定右指针 $r$，使得 $[l,r]$ 是极长的合法序列（即满足 $l \le i < j \le r$ 的任意整数对 $(i,j)$ 有 $|A_i - A_j| \ge D$）。可以发现随着 $l$ 的增大，$r$ 单调不降，因此可以双指针。问题转化为判定 $[l,r]$ 是否合法。

我们可以开一个 multiset，然后每次右移右指针时先把 $A_r$ 插入，然后查询 $A_r$ 的前驱和后继判一下差的绝对值是否 $\ge D$，如果是那么就合法，反之不合法，再从 multiset 里删去它。每次右移左指针是从 multiset 里删去 $A_l$ 即可。

时间复杂度 $O(n \log n)$。
::::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
#define void inline void
using namespace std;
const int maxn = 4e+5 + 5;
int n, d, ans;
int a[maxn];
multiset<int> st;
inline bool check(int x) {
    if (st.count(x)) return 0;
    auto it = st.insert(x);
    if (it != st.begin()) {
        auto it2 = it;
        it2--;
        if (abs(*it2 - x) < d) {
            st.erase(x);
            return 0;
        }
    }
    auto it3 = it;
    it3++;
    if (it3 == st.end()) return 1;
    if (abs(*it3 - x) < d) {
        st.erase(x);
        return 0;
    }
    return 1;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> d;
    for (int i = 1; i <= n; i++) cin >> a[i];
    int r = 0;
    for (int l = 1; l <= n; l++) {
        while (r < n && check(a[r + 1])) {
            r++;
        }
        ans += r - l + 1;
        st.erase(a[l]);
    }
    cout << ans;
    return 0;
}
```

::::

---

### 题解 16：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-10 07:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cal171yp

## Solution

对于合法区间 $[l,r]$ 发现 $r$ 右移时还要使区间合法，$l$ 也应该不断右移，考虑双指针。

这里用 `multiset` 维护这个序列。具体地，对于每一个 $r$，找出其前驱和后继。如果 $r$ 和其前驱或后继差的绝对值小于 $D$ 就一直右移 $l$，直到合法。右移 $l$ 的同时删去原来的 $l$ 对应的元素。

注意不存在前驱和后继，和集合为空的情况特判。

## Code

```cpp
// Code By CommandSR (uid 844860)
const int N = 4e5 + 5;
int n, d, a[N];
void mian() {
	cin >> n >> d;
	F(i, 1, n) {
		cin >> a[i];
	}
	multiset<int> s;
	int ans = 0;
	for (int l = 1, r = 1; r <= n; ++r) {
		bool flag = 1;
		if (!s.empty()) {
			auto it = s.lower_bound(a[r]);
			if (it != s.begin()) {
				auto pp = prev(it);
				if (a[r] - *pp < d) flag = 0;
			}
			if (it != s.end()) {
				if (*it - a[r] < d) flag = 0; 
			}
		}
		while (!flag) {
			s.erase(s.find(a[l])), ++l;
			if (s.empty()) {
				flag = 1;
				break;
			}
			auto it = s.lower_bound(a[r]);
			flag = 1;
			if (it != s.begin()) {
				auto pp = prev(it);
				if (a[r] - *pp < d) flag = 0;
			}
			if (it != s.end()) {
				if (*it - a[r] < d) flag = 0; 
			}
		}
		s.insert(a[r]);
		ans += (r-l+1);
	} 
	cout << ans << '\n';
}
```

---

### 题解 17：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：NaPF6（UID 906854）
- 发布时间：2026-02-10 10:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i5vl2hz5

显然地，如果一个区间满足条件，那么它的子区间也一定满足条件。那么我们就可以用双指针来做。

具体地，我们用一个 set 来维护当前区间里的数。当要添加新的数时，我们在 set 里查找它的前驱和后继，也就是和它相差最小的两个数，如果差值都 $\ge D$，就将它加到 set 里面。删除就直接用 erase 函数。

:::info[Code]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=4e5+5;
int n,a[N],d;ll ans;
set<int> s;
int pre(int x){
	auto it=s.lower_bound(x);
	return it==s.begin()?0:*(--it);
}
int nxt(int x){
	auto it=s.upper_bound(x);
	return it==s.end()?0:*it;
}
bool check(int x){
	int Pre=pre(x),Nxt=nxt(x);
	if(s.find(x)!=s.end())return 0;
	if(Pre&&x-Pre<d)return 0;
	if(Nxt&&Nxt-x<d)return 0;
	return 1;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>d;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int l=1,r=1;l<=n;l++){
		while(r<=n&&check(a[r])){
			s.insert(a[r]);
			r++;
		}
		ans+=r-l;
		s.erase(a[l]);
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 18：题解：AT_abc444_e [ABC444E] Sparse Range

- 作者：fan_xiaoyi（UID 1495223）
- 发布时间：2026-02-09 20:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/limwb6xk

# AT_abc444_e [ABC444E] Sparse Range
## 思路
题目要求求出满足对于所有的 $1\le l\le r\le n$ 所构成的区间，能使得区间中所有数之间的差值都大于 $D$ 的 $(l,r)$ 对数总和。  
注意到对于每个区间，这个要求都比它的子区间更难达到。  
所以对于每一个 $r$，若 $l_1<l_2\le r$，则若 $(l_1,r)$ 满足要求，它的子区间 $(l_2,r)$ 显然一定也满足要求。  
而若要从 $l_2$ 推到 $l_1$，则需要所有 $l_1$ 和 $l_2$ 中间的数之间满足要求，且这些数都与 $l_2$ 到 $r$ 中间的数满足要求。  
考虑使用双指针。  
从大到小枚举 $l$，全局变量 $r$，每当有一个新的 $l$，就二分找现在小于等于它的最大的数和大于等于它的最小的数，如果差值小于 $D$，就将 $r$ 减一，然后再判断，直到满足为止，然后从 $l$ 到现在的新 $r$ 之间的所有区间全都满足，不从 $l$ 出发的前面统计过了，所以直接加上 $r-l+1$ 就行了。  
由于每个 $r$ 都只会被枚举一次，所以可以通过。
## 代码
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second 
#define int long long
#define pii pair<int,int>
#define fep(i,s,e) for(int i=s;i<e;i++)
#define pef(i,s,e) for(int i=s;i>e;i--)
#define rep(i,s,e) for(int i=s;i<=e;i++)
#define per(i,s,e) for(int i=s;i>=e;i--)
namespace FastIO{
	template<typename T>inline void read(T &x){
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
	template<typename T>void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
}
using namespace std;
using namespace FastIO;
const int N=4e5+7;
const int inf=1e18;
int n,d,ans,a[N];
map<int,int>mp;
signed main(){
	read(n,d);
	rep(i,1,n)read(a[i]);
	int r=n;mp[inf]=1;mp[-inf]=1;
	per(l,n,1){
		while(1){
			auto it=mp.lower_bound(a[l]);
			int upr=(*it).fir;
			int lwr=(*(--it)).fir;
			if((a[l]-lwr>=d||lwr==-inf)&&(upr-a[l]>=d||upr==inf))break;
			else{
				mp[a[r]]--;
				if(mp[a[r]]==0)mp.erase(a[r]);
				r--;
			}
		}
		mp[a[l]]++;
		ans+=(r-l+1);
	}
	print(ans);
}
```

---

### 题解 19：AT_abc444_e

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-02-08 07:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0qig8xtb

## 做法
考虑类似双指针的思路，从小到大枚举左端点。然后维护右端点。因为当 $(l,r)$ 是一对合法点对，$\forall l\le l'\le r'\le r,(l',r')$ 也是一对合法点对。

那么对于一个 $l$，它可以继承 $l-1$ 的 $r$。并再尽可能的向后延伸，找到最大的可以满足的 $r$。

每次判断 $r+1$ 是否可行，只需要用```multiset```维护当前 $l,r$ 区间的所有元素；二分找到第一个大于等于它和第一个小于等于它的数，然后判断两者是否都满足与 $a_{r+1}$ 的差值大于等于 $D$ 即可。

## 赛时代码
::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=4e5+10;
int n,d,a[N],ans=0;
multiset<int>p;
bool check(int x)
{
	auto mid=p.lower_bound(x);
	auto midd=p.lower_bound(x-d+1);
	if(mid!=p.end() && abs(*mid-x)<d)return false;
	if(midd!=p.end() && abs(*midd-x)<d)return false;
	return true;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>d;
	for(int i=1;i<=n;i++)cin>>a[i];
	int r=0;
	for(int l=1;l<=n;l++)
	{
		if(r<l)
		{
			r=l;
			p.clear();
			p.insert(a[l]);
		}
		else
		{
			if(l!=1)p.erase(p.find(a[l-1]));
		}
		while(r<n && check(a[r+1]))
		{
			r++;
			p.insert(a[r]);
		}
//		cout<<l<<" "<<r<<"\n";
		ans+=(r-l+1);
	}
	cout<<ans;
	return 0;
}
```
::::

---

### 题解 20：[ABC444E] Sparse Range

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-02-07 22:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rt1769xb

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc444_e)
## 思路
滑动窗口，先固定左端点。对于当前窗口建一个 set，每次加入新元素时，在这个 set 中二分查找，如果这个新元素的前驱和后继与该元素的差的绝对值 $\ge d$，则可以加入新元素，否则结束。  
设在固定左端点为 $l$ 之后，右端点最远可以到达 $r$，此时答案增加 $r-l+1$。  
很明显左端点为 $l+1$，右端点为 $r$ 的区间也一定满足条件，于是继续让右端点向右移动到最大的 $R$。  
则左端点为 $l+1$，右端点为 $l+1$ 到 $R$ 的区间均满足条件。  
将 $l$ 赋值为 $l+1$，将 $r$ 赋值为 $R$，继续上述操作，就能得到答案。  
当然，左端点向右移时，不要忘记把左端点对应的数在 set 中删去。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 4e5 + 10;
int n,d,a[N];
#define pii pair<int,int>
signed main()
{
	n = read(); d = read();
	for(int i = 1;i <= n;i++)	a[i] = read();
	set<pii> s;
    int L = 1,R = 1,ans = 0;
    while(L <= n)
	{
        while(R <= n)
		{
            int x = a[R];
            auto it = s.lower_bound({x,0});
            bool flag = false;
            int id = n + 1;
            if(it != s.begin())
			{
                auto pre = prev(it);
                if(x - pre->first < d)
				{
                    flag = true;
                    id = min(id,pre->second);
                }
            }
            if(it != s.end())
			{
                if(it->first - x < d)
				{
                    flag = true;
                    id = min(id,it->second);
                }
            }
            if(flag)	break;
            s.insert({x,R});
            R++;
        }
        if(R <= n)
		{
            int id = n + 1,x = a[R];
            auto it = s.lower_bound({x,0});
            if(it != s.begin())
			{
                auto pit = prev(it);
                if(x - pit->first < d)	id = min(id,pit->second);
            }
            if(it != s.end())
			{
                if(it->first - x < d)	id = min(id,it->second);
            }
            int i = id;
            int len = i - L + 1;
            ans += len * R - (i + L) * len / 2;
            for(int j = L;j <= i;j++)	s.erase({a[j],j});
            L = i + 1;
        }
		else
		{
            int len = n - L + 1;
            ans += len * (len + 1) / 2;
            break;
        }
    }
    writeln(ans);
    return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc444/submissions/73088132)

---

### 题解 21：【题解】AT_abc444_e [ABC444E] Sparse Range

- 作者：YuYuanPQ（UID 1029900）
- 发布时间：2026-02-10 09:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ge0ijm1k

先来讲讲 [赛时的垃圾做法](https://atcoder.jp/contests/abc444/submissions/73109530)：枚举 $i$，二分 $j$，$\text{check}$ 的时候暴力用 `multiset` 维护，`insert` 元素，然后遍历一遍判断。

当然是 T 了的，但是可以从上面优化出下面的正解（是官解）。\
思考什么会比较耗时：\
显然，遍历 `insert` 和判断是最耗时的。\
而且，为什么每次循环都要重新插入啊？？...

注意到，每次 $i$ 都是递增的，而最靠后的满足要求的二元组 $(i,j)$ 的 $j$ 显然也是递增的。\
也就是说，后面的 $i$，完全可以利用前面的信息来节省时间。\
于是我们就可以用一个类似滑动窗口的东西，$\mathcal{O}(n)$ 维护插入（每个数都只用插入一次）。

考虑怎么 `check`。\
上面的做法太暴力了。\
每次插入，我们考虑新数而不是整个序列。\
对于一个新插入的数，在 `multiset` 里寻找和它最接近的 $2$ 个数，看看差是否都 $\geq D$。
> 如果最接近的（差最小的）数都满足条件，那么差值更大的数显然也满足条件。

注意，刚开始时 `multiset` 里没有元素，需要先插入极小值和极大值（避免 `lower_bound` 出问题）。

## Code
```cpp
#include<bits/stdc++.h>

typedef int IT;
typedef long long LL;
typedef __int128 int128;
typedef double DB;
typedef long double LDB;

#define pb push_back
#define fst first
#define sec second
#define psh push
#define mkp make_pair
#define PII pair<IT,IT>
#define PLI pair<LL,IT>
#define lowbit(x) ((x)&(-x))

using namespace std;

const int N=4e5+10,V=1e9;
const int INF=1e9+10;

int n,D;
int a[N];

multiset<int>st;

LL ans;

int main(){
    scanf("%d %d",&n,&D);
    for(int i=1;i<=n;i++) scanf("%d",&a[i]);

    int t=1;
    st.insert(1-INF),st.insert(V+INF);
    for(int i=1;i<=n;i++){
        while(t<=n){
            auto it=st.lower_bound(a[t]);
            if(1ll*(*it)-a[t]<D) break;
            it--;
            if(1ll*a[t]-(*it)<D) break;
            st.insert(a[t]);
            t++;
        }
        ans+=(t-i);// (t-1-i+1);
        st.erase(st.find(a[i]));
    }
    
    printf("%lld\n",ans);
    return 0;
}
```

[Link](https://atcoder.jp/contests/abc444/submissions/73172633)

---

### 题解 22：【双指针、权值树状数组】ABC444E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-02-07 20:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfol5vfu

# 【双指针、权值树状数组】ABC444E

[原题链接](https://atcoder.jp/contests/abc444/tasks/abc444_e)

## 简要题意

给定一个长度为 $N$ 的序列 $A$ 和一个正整数 $D$。

求满足以下条件的整数对 $(L, R)$ 的数量：

- $1 \leq L \leq R \leq N$
- 区间 $[L, R]$ 内任意两个不同的元素 $A_i, A_j$ 的差的绝对值都至少为 $D$，即 $|A_i - A_j| \geq D$。

## 思路

对于一个固定的右端点 $R$，如果左端点 $L$ 满足条件，那么当 $L$ 增大时，区间变为 $[L+1, R]$，其包含的元素更少，约束更宽松，显然也一定满足条件。这种**单调性**启发我们使用双指针来解决。

我们维护一个窗口 $[L, R]$。每次右移 $R$ 时，我们需要检查新加入的元素 $A_R$ 是否与当前窗口内的已有元素冲突。

- **冲突条件**：窗口中存在某个数 $x$，使得 $|A_R - x| < D$。
- **等价转换**：窗口中存在某个数 $x \in [A_R - D + 1, A_R + D - 1]$。

如果存在冲突，我们就不断向右移动左指针 $L$，并在权值工具中移除 $A_L$，直到窗口内不再有落在上述区间内的数。

由于 $A_i$ 的值域高达 $10^9$，我们无法直接开数组维护。需要使用**权值树状数组配合离散化**：

- 需要离散化的值包括：所有的 $A_i$、查询边界 $A_i - D + 1$ 以及 $A_i + D - 1$。
- 树状数组记录当前窗口内每个数值出现的次数，即可快速判断窗口内是否存在冲突元素。

对于每一个固定的 $R$，在调整完 $L$ 后，以 $R$ 为右端点的合法区间共有 $(R - L + 1)$ 个。累加这些贡献即为最终答案。

时间复杂度：离散化排序 $O(N \log N)$，双指针过程中每个元素进出树状数组各一次，复杂度为 $O(N \log N)$。总复杂度 $O(N \log N)$。

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

struct FenwickTree {
    int size;
    vector<int> tree;

    FenwickTree(int n) : size(n), tree(n + 1, 0) {}

    void update(int i, int x) {
        for (; i <= size; i += i & -i) {
            tree[i] += x;
        }
    }

    int query(int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) {
            sum += tree[i];
        }
        return sum;
    }

    int query(int l, int r) {
        if (l > r) return 0;
        return query(r) - query(l - 1);
    }
};

void solve() {
    int n;
    LL d;
    cin >> n >> d;  

    vector<LL> a(n + 1);
    vector<LL> b;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        b.push_back(a[i]);
        b.push_back(a[i] - d + 1);
        b.push_back(a[i] + d - 1);
    }

    sort(b.begin(), b.end());
    b.erase(unique(b.begin(), b.end()), b.end());

    auto get_id = [&](LL val) {
        return lower_bound(b.begin(), b.end(), val) - b.begin() + 1;
    };

    FenwickTree fen(b.size());
    LL ans = 0;
    int l = 1;

    for (int r = 1; r <= n; r++) {
        int cur_val_id = get_id(a[r]);
        int lo = get_id(a[r] - d + 1);
        int hi = get_id(a[r] + d - 1);

        while (fen.query(lo, hi) > 0) {
            fen.update(get_id(a[l]), -1);
            l++;
        }

        fen.update(cur_val_id, 1);
        ans += (r - l + 1);
    }

    cout << ans << endl;
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);

    int T = 1;
    // cin >> T; 
    while (T--) {
        solve();
    }

    return 0;
}
```

---

### 题解 23：ABC444 E题解

- 作者：jianglai0119（UID 1058825）
- 发布时间：2026-02-07 21:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y4i30hqb

由简入难。

从暴力开始想起。

:::info[简单想法]{open}

### 想法一

枚举区间的左端点和右端点，然后在这区间中枚举任意两个，判断是否可行。

理论时间复杂度 $O(n^4)$。

### 想法二

> 可以发现，如果排序后的区间相邻两项的差 $\ge D$，那么这个区间就一定可行。

枚举左端点和右端点，然后复制数组后排序判断。

理论时间复杂度 $O(n^3\log n)$。

### 想法三

如果我们把枚举右端点和排序一起做就好了。

第一办法：插入排序，  
理论时间复杂度 $O(n^3)$。

第二办法：**STL 集合 multiset**，  
理论时间复杂度 $O(n^3\log n)$。

### 想法四

> 如果原本的区间是可行的，那么如果再加入一个数 $x$ 可行，  
> 则原本区间 $\le x$ 中的最大值 $l$ 满足 $x-l\ge D$，  
> 且原本区间 $\ge x$ 中的最小值 $r$ 满足 $r-x\ge D$，  
> 反之就不可行。

使用 multiset 维护。  
理论时间复杂度 $O(n^2\log n)$。
:::
### 正解思路

> **如果一个大的区间可行，那么它包含的一个小区间一定可行。**
>

假如我们枚举到了 $[l,r)$，发现加上 $r$ 不可行，那么我们实际可以继续枚举 $[l+1,r)$。  

用想法四的方法。

时间复杂度 $O(n\log n)$。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
multiset<int> S;
int n,d,ans,a[400005];
int read(){
	int ret=0;bool f=1;char c=getchar();
	while(!isdigit(c)){if(c=='-')f=!f;c=getchar();}
	while(isdigit(c))ret=ret*10+(c&15),c=getchar();
	return f?ret:-ret;
}
signed main(){
	n=read(),d=read();
	for(int i=1;i<=n;i++)a[i]=read();
	int l=1,r=1;
	for(;l<=n;l++){
		if(S.empty())S.insert(a[l]),r++;//枚举到[l,l)，添加 l
		while(r<=n){//[l,r)
			if(a[r]<*S.begin()){//比最小值小
				if(*S.begin()-a[r]<d)break;//与最小值差太小
			}else if(a[r]>*S.rbegin()){//比最大值大
				if(a[r]-*S.rbegin()<d)break;//与最大值差太小
			}else{
				int up=*S.lower_bound(a[r]),dn=*--S.upper_bound(a[r]);
                //up ☞ 大于等于当前的最小值，dn ☞ 小于等于当前的最大值
				if(up-a[r]<d||a[r]-dn<d)break;
			}
			S.insert(a[r]);
			r++;
		}
		ans+=r-l;//(r-1)-l+1
		S.erase(S.find(a[l]));
	}
	cout<<ans;
	return 0;
}

```

---

