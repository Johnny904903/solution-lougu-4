# CF79C Beaver

- 难度：提高+/省选−（difficulty=4）
- 标签：字符串, 动态规划 DP, 贪心, 哈希 hashing
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF79C

## 题目描述

给定一个字符串 $s$ 和 $n$ 个字符串 $b_1, b_2, \cdots, b_n$。

求 $s$ 中最长的连续子串使得这个子串不包含任意的 $b_i$，使得 $1 \le i \le n$。

## 输入格式

共 $n + 2$ 行。

第一行，为一个字符串 $s$。

第二行，为一个正整数 $n$。

接下来 $n$ 行，为 $b_1$ 到 $b_n$。

## 输出格式

一行，两个正整数，表示最长子串的长度和它的起始位置。

如果有多个最长子串长度相同，则输出任意一个的起始位置即可。

## 样例

### 样例输入 #1

```text
Go_straight_along_this_street
5
str
long
tree
biginteger
ellipse
```

### 样例输出 #1

```text
12 4
```

### 样例输入 #2

```text
IhaveNoIdea
9
I
h
a
v
e
N
o
I
d
```

### 样例输出 #2

```text
0 0
```

### 样例输入 #3

```text
unagioisii
2
ioi
unagi
```

### 样例输出 #3

```text
5 5
```

## 提示

- $1 \le |s| \le 10^5$。
- $1 \le n \le 10$。
- $1 \le |b_i| \le 10$。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：CF79C Beaver

- 作者：woden（UID 1124941）
- 发布时间：2026-05-01 10:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0r7qiem3

考虑将每个 $b_i$ 在 $s$ 中的所有出现记录下来，然后找到最长的不包括任何完整出现的区间。

考虑对区间按照左端点降序排序后倒序处理，具体地，令 $m=|s|$，对于 $\forall 1\le i \le m$，我们找到所有区间 $[l,r]$，使得 $l\ge i$，即所有全部在 $i$ 后面的区间，求出这些区间最小的 $r$，则答案就是 $r-i$，对所有答案取最大值即可。

我们发现数据小得可爱，所以暴力匹配每个字符串即可。

::::success[code]
```cpp
const int N=1e5+99;
string s;
int m;
string b[13];
int n;
vector<pii>v;
signed main(){
	cin>>s;
	m=s.size();
	s=' '+s;
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>b[i];
	}
	for(int i=1;i<=m;i++){
		for(int j=1;j<=n;j++){
			bool flg=1;
			for(int k=0;k<b[j].size();k++){
				if(i+k>m){
					flg=0;
					break;
				}
				if(b[j][k]!=s[i+k]){
					flg=0;
					break;
				}
			}
			if(flg){
				v.push_back({i,i+b[j].size()-1});
			}
		}
	}
	sort(v.begin(),v.end(),greater<pii>());
	int ans=0,st=1,r=m+1;
	for(int i=m,j=0;i;i--){
		while(j<v.size()&&v[j].fi>=i){
			r=min(r,v[j].se);
			j++;
		}
		if(r-i>ans){
			ans=r-i;
			st=i;
		}
	}
	cout<<ans<<' '<<st-1<<endl;
	return 0;
}
```
::::

---

### 题解 2：CF79C

- 作者：Lily_White（UID 87696）
- 发布时间：2021-10-16 23:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/koudxljp

我们首先在原串里找出所有的限制串，这可以使用字符串哈希在 $O(nk)$ 时间内完成，这儿 $n$ 是原串长度， $k$ 是限制的字符串个数。

接着对每个匹配段开始的位置记录**以这个点开始的限制的字符串中右端点最靠右的一个**。

接着倒序扫描，维护当前答案段的右端点，若它已经覆盖了一个限制串，把它改为这个限制串右侧端点下标 $-1$ 就好了。

如果不用字符串哈希那复杂度是 $O(nkL)$，$L$ 为 $b_i$ 长度，如果正常出题人的话肯定不会放过去的。

```cpp
/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/. */

#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
typedef pair<int, int> pii;
#define repn(i, n) for (int i = 1; i <= (int)n; i++)
#define rep(i, n) for (int i = 0; i < (int)n; i++)
#define repr(i, m, n) for (int i = (int)m; i <= (int)n; i++)
#define repd(i, m, n) for (int i = (int)m; i >= (int)n; i--)
#define ttt template <typename T>
#define chmax(a, b) a = max(a, b)
#define chmin(a, b) a = min(a, b)
#define eprintf(...) ;  // fprintf(stderr, __VA_ARGS__)
const int INF = 0x3f3f3f3f;
ttt inline T rd(T& x) {
  x = 0;
  T neg = 1;
  char c = 0;
  while (c < '0' || c > '9') {
    if (c == '-') neg = -1;
    c = getchar();
  }
  while (c >= '0' && c <= '9') {
    x = x * 10 + c - 48;
    c = getchar();
  }
  x *= neg;
  return x;
}
// -------- Item Get Border Line! -----------
// Don't forget to use long long if needed!
using ull = unsigned long long;
const int base = 13331;
struct Hasher {
  ull h[100010], p[100010];
  int n;
  void initHash(string& s) {
    n = s.length();
    if (s.front() != '%') s = "%" + s;
    p[0] = 1;
    repn(i, n) {
      h[i] = h[i - 1] * base + (s[i] - '0' + 1);
      p[i] = p[i - 1] * base;
    }
  }
  ull getRangeHash(int l, int r) { return h[r] - h[l - 1] * p[r - l + 1]; }
  ull getHash(void) { return getRangeHash(1, n); }
} H, h[11];
int n, k;
string b[11];
int len[11];
int rightEnd[100010];
int main() {
  string s;
  cin >> s;
  n = s.length();
  H.initHash(s);
  rd(k);
  repn(i, k) {
    cin >> b[i];
    len[i] = b[i].length();
    h[i].initHash(b[i]);
  }
  // find all matching positions
  memset(rightEnd, 0x3f, sizeof(rightEnd));
  repn(j, k) {
    repn(i, n) {
      if (i + len[j] - 1 > n) break;
      if (s[i] != b[j][1]) continue;
      eprintf("i = %d, %llu, %llu\n", i, H.getRangeHash(i, i + len[j] - 1),
              h[j].getHash());
      if (H.getRangeHash(i, i + len[j] - 1) == h[j].getHash()) {
        chmin(rightEnd[i], i + len[j] - 1);
      }
    }
  }
  // repn(i, n) sum[i] += sum[i - 1];
  // repn(i, n) {eprintf("%d ", rightEnd[i]);} eprintf("\n");
  int cur = n, ans = 0, ansi = 0;
  repd(i, n, 1) {
    if (rightEnd[i] <= cur) cur = rightEnd[i] - 1;
    if (cur - i + 1 >= ans) {
      ans = cur - i + 1;
      ansi = i - 1;
    }
  }
  printf("%d %d\n", ans, ansi);
}
```

---

### 题解 3：题解：CF79C Beaver

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-08-23 19:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bv6ll711

### 题目链接

[CF79C Beaver](https://www.luogu.com.cn/problem/CF79C)

### 题目解法

先看一眼数据范围，我们发现数据太小了，直接暴力匹配即可。

考虑 dp，定义 $dp_i$ 表示以 $i$ 为右边界的满足条件的最长连续子串。

接下来考虑如何转移。

我们将所有的 $b$ 的右边界在 $i$ 这一位上对齐，然后看是否能跟 $s$ 匹配。设 $mn$ 为能匹配的字符串的最小长度。  
那么，$dp_i$ 至多为 $mn-1$。任何长度大于该数的串均至少包含一个 $b$。同时，如果不考虑任何限制，自然有 $dp_i=dp_{i-1}+1$。

所以最终的转移方程就是 $dp_i=\min(dp_{i-1}+1,mn-1)$。

### 代码实现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
string s;
int a[15];
int dp[5000005];
string b[15];
int n,q; 
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	cin>>s;
	n=s.size();
	cin>>q;
	for (int i=1;i<=q;i++) cin>>b[i];
	for (int i=0;i<n;i++){
		int mn=4e18;
		for (int j=1;j<=q;j++){
			int k1=i,k2=b[j].size()-1;
			while (1){
				if (s[k1]!=b[j][k2]) break;
				k1--,k2--;
				if (k1<0 || k2<0){
					if (k2<0) mn=min(mn,(int)b[j].size());
					break;
				}
			}
		}
		dp[i+1]=min(dp[i]+1,mn-1);
	}
	int mx=0,mx1=0;
	for (int i=1;i<=n;i++){
		if (dp[i]>mx){
			mx=dp[i];
			mx1=i-dp[i]; 
		}
	}
	cout<<mx<<" "<<mx1;
    return 0;
}
```

---

### 题解 4：CF79C Beaver 题解

- 作者：Lin_Yi_Rui（UID 1126422）
- 发布时间：2026-04-25 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/50rgvfim

## 题意
寻找主串中不包含任何匹配串的最大区间长度。
## 分析
首先要找到所有等于匹配串的区间。

那么问题变为：  
给定若干区间，求不完整包含它们中任意一个的最大区间。
## 实现
匹配字符串可以使用**字符串哈希**实现。

然后对区间排序，显然两相邻区间产生的最大贡献为：
$$ (r_{i+1}-1)-(l_i+1)+1=r_{i+1}-l_i-1$$
![](https://cdn.luogu.com.cn/upload/image_hosting/cvyiltb5.png)

另外，第一个区间不止可以和第二个区间产生贡献，    
它也可以和开头产生贡献，即 $[0,r_1-1]$ 也是合法的。

同理，在最后 $[l_n+1,end]$ 也是合法的。

## 注意
区间需要去重，防止如图的情况。
![](https://cdn.luogu.com.cn/upload/image_hosting/ruyone7q.png)
> $1$ 号区间的相邻是 $2$ 号区间，故答案为蓝色部分。  
> 但这样显然不正确，因为包含了 $3$ 号区间。

因此我们要删除像 $2$ 号区间这样，**内部包含有其他区间**的区间。

即**保证区间右端点严格递增**。    
可以使用**单调栈**实现。

## Code
```cpp
#include<iostream>
#include<vector>
#include<algorithm>

using namespace std;
typedef long long ll;

const int N = 1e5+5;
//使用双值哈希 更安全
ll mod[2] = {1000000009,999999937},base[2] = {20100719,1145141};
ll Hash(string s) {
	ll h0 = 0,h1 = 0;
	for(char c:s) {
		h0 = (h0*base[0]+c)%mod[0];
		h1 = (h1*base[1]+c)%mod[1];
	}
	return h0*(1000000000)+h1;
}

//单调栈去重
vector<pair<int,int>> v;
int sta[N],top = 0;
void Unique() {
	for(int i = 0; i < v.size(); i ++) {
		while(top && v[sta[top-1]].second >= v[i].second) top --;
		sta[top++] = i;
	}
}
int main() {
	string s;
	int n;
	cin >> s >> n;
	int len = s.size();
	while(n --) {
		string t;
		cin >> t;
		ll hs = Hash(t);
		for(int i = 0; i < len-(int)t.size()+1; i ++) {
			if(Hash(s.substr(i,t.size())) == hs)
				v.push_back({i,i+(int)t.size()-1});
		}
	}
	
	if(v.size() == 0) {
		cout << len << " 0";
		return 0;
	}
	sort(v.begin(),v.end());
	Unique();
	int pos = 0,ans = v[sta[0]].second;
	for(int i = 0; i < top; i ++) {
		if((i+1<top ? v[sta[i+1]].second:len) - v[sta[i]].first-1 > ans) {
			ans = (i+1<top ? v[sta[i+1]].second:len) - v[sta[i]].first-1;
			pos = v[sta[i]].first+1;
		}
	}
	cout << ans << " " << pos;
}
```
> 时间复杂度 $O(|s|\cdot \sum |b_i|)$。
> 
> 但 `Hash(s.substr(i,t.size()))` 多次取子串的操作，  
> 会造成额外的内存开销，常数较大。

因此可以使用**前缀哈希**进行优化
```cpp
#include<iostream>
#include<vector>
#include<algorithm>

using namespace std;
typedef long long ll;
typedef pair<ll,ll> pll;

const int N = 1e5+5;

string s;
int n,len;
struct HASH {
	ll mod[2] = {1000000009,999999937},base[2] = {20100719,1145141},powb[2][N];
	pll h[N];

	pll Hash_str(string s) {
		ll h0 = 0,h1 = 0;
		for(char c:s) {
			h0 = (h0*base[0]+c)%mod[0];
			h1 = (h1*base[1]+c)%mod[1];
		}
		return make_pair(h0,h1);
	}

	
	void init() {
		powb[0][0] = powb[1][0] = 1;
		for(int i = 1; i <= len; i ++) {
			h[i].first = (h[i-1].first*base[0]+s[i])%mod[0];
			h[i].second = (h[i-1].second*base[1]+s[i])%mod[1];

			powb[0][i] = (i==0?1:powb[0][i-1]*base[0])%mod[0];
			powb[1][i] = (i==0?1:powb[1][i-1]*base[1])%mod[1];
		}
			
	}
	pll Hash_main(int l,int r) {
		return make_pair((h[r].first- h[l-1].first*powb[0][r-l+1]%mod[0] +mod[0])%mod[0],
						(h[r].second- h[l-1].second*powb[1][r-l+1]%mod[1] +mod[1])%mod[1]);
	}
}Hash;

vector<pair<int,int>> v;
int sta[N],top = 0;
void Unique() {
	for(int i = 0; i < (int)v.size(); i ++) {
		while(top && v[sta[top-1]].second >= v[i].second) top --;
		sta[top++] = i;
	}
}

int main() {

	cin >> s >> n;
	len = s.size();
	//下标从 1 开始 方便计算
	s = " "+s;
	Hash.init();
	while(n --) {
		string t;
		cin >> t;
		pll hs = Hash.Hash_str(t);
		for(int i = 1; i <= len-(int)t.size()+1; i ++) {
			if(Hash.Hash_main(i,i+(int)t.size()-1) == hs)
				v.push_back({i,i+(int)t.size()-1});
		}
	}
	
	if(v.size() == 0) {
		cout << len << " 0";
		return 0;
	}
	sort(v.begin(),v.end());
	Unique();
	int pos = 1,ans = v[sta[0]].second-1;
	for(int i = 0; i < top; i ++) {
		if((i+1<top ? v[sta[i+1]].second:len+1) - v[sta[i]].first-1 > ans) {
			ans = (i+1<top ? v[sta[i+1]].second:len+1) - v[sta[i]].first-1;
			pos = v[sta[i]].first+1;
		}
	}
	cout << ans << " " << pos-1;
}
```
> 时间复杂度 $O(n\cdot |s| + k\log k)$
>
> 使用前缀哈希后，   
> 预处理 $O(|s|)$，查询降到了 $O(1)$。

---

### 题解 5：CF79C Beaver 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-04-18 23:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/unt9p54b

没看数据范围哈以为是 AC 自动机呢。

每一个字符串 $b$ 都会对区间的选择有限制，如果 $b$ 在 $s$ 种出现的位置为 $[l_i,r_i]$，那么在选择区间的时候就不能包含 $[l_i,r_i]$，这一部分可以用哈希匹配，~~虽然暴力好像也能过~~。

接下来就是一个经典问题了，我们从右到左枚举这个区间的左端点 $x$，右端点 $y$ 需要满足 $\forall l_i \ge x,y\le r_i$，那就只需要将所有区间按 $l_i$ 降序排，去后缀最小值即可。

具体的可以看代码。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 5e5 + 10, M = 12;
const int base = 163, p = 1e9 + 7;
char s[N], t[M][100];
int n, m, h[N], pw[N];
struct node { int l, r; };
vector<node> a;
bool cmp(node x, node y) { return x.l > y.l; }

int get(int l, int r) { return ((h[r] - 1ll * h[l-1] * pw[r-l+1]) % p + p) % p; }

signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr); cout.tie(nullptr);
	
	cin >> (s + 1);
	n = strlen(s + 1);
	cin >> m;
	for (int i = 1;i <= m;i++)
		cin >> (t[i] + 1);
	pw[0] = 1;
	for (int i = 1;i <= n;i++)
		h[i] = (1ll * h[i-1] * base + s[i]) % p, pw[i] = 1ll * pw[i-1] * base % p;
	for (int i = 1;i <= m;i++)
	{
		int len = strlen(t[i] + 1), temp = 0;
		for (int j = 1;j <= len;j++)
			temp = (1ll * temp * base + t[i][j]) % p;
		for (int j = 1;j + len - 1 <= n;j++)
			if (get(j, j + len - 1) == temp)
				a.push_back({j, j + len - 1});
	}
	sort(a.begin(), a.end(), cmp);
	int now = n + 1, ans = 0, ansk = 1;
	for (int i = n, j = 0;i >= 1;i--)
	{
		while (j < (int)a.size() && a[j].l >= i) now = min(now, a[j].r), j++;
		if (now - i >= ans) ans = now - i, ansk = i; 
	}
	cout << ans << " " << ansk - 1 << "\n";
	
	return 0;
}
```

---

