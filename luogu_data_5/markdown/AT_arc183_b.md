# AT_arc183_b [ARC183B] Near Assignment

- 难度：提高+/省选−（difficulty=5）
- 标签：分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc183_b

## 题目描述

给定两个长度为 $n$ 的序列 $A,B$ 以及整数 $k$，可以进行以下操作任意多次（也可以不操作）：

选择两个整数 $i,j$（$1\le i,j\le n$）满足 $|i-j|\le k$，将 $a_i$ 的值变为 $a_j$。

求是否可以将 $A$ 序列变为 $B$ 序列，如果可以，输出 `Yes`，否则输出 `No`。多组询问。

## 输入格式

第一行一个正整数 $T$ 表示数据组数。

每组数据第一行两个正整数 $n,k$，题目接下来两行分别 $n$ 个数表示序列 $A$ 和 $B$。

## 输出格式

对于每一组数据，输出 `Yes` 表示可以将 $A$ 变为 $B$，否则输出 `No`。

## 样例

### 样例输入 #1

```text
4
3 1
1 1 2
1 2 2
5 4
2 4 5 1 3
2 1 3 2 2
13 1
3 1 3 3 5 3 3 4 2 2 2 5 1
5 3 3 3 4 2 2 2 2 5 5 1 3
20 14
10 6 6 19 13 16 15 15 2 10 2 16 9 12 2 6 13 5 5 9
5 9 6 2 10 19 16 15 13 12 10 2 9 6 5 16 19 12 15 13
```

### 样例输出 #1

```text
Yes
Yes
No
Yes
```

## 提示

样例的第 1 组数据解释：

选择 $i=2,j=3$，则 $a_2\leftarrow a_3=2$，$A$ 变成 $(1,2,2)$。

对于所有数据，满足：$1\le T\le 1.25\times 10^5,1\le k<n\le 2.5\times 10^5,\forall a_i,b_i \le n,\sum n\le2.5\times 10^5$。保证输入的数都是整数。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc183_b [ARC183B] Near Assignment

- 作者：ケロシ（UID 511639）
- 发布时间：2024-08-26 16:45
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/1zup5tdy

小清新结论题。

这种题赛时花一点时间还是能想出来的。

首先考虑 $b$ 数组里出现 $a$ 数组里没有的数，那么一定不合法。

其次考虑 $a$ 可以通过什么神秘的方式变成 $b$。

首先考虑 $b$ 可能有很多连续段，那么每个连续段里只需一个位置 $a$ 等于 $b$ 就能以将整个连续段变成 $a$ 等于 $b$ 的，设将连续段缩成一个数后组成的序列为 $e$，长度为 $tot$。

不难发现可以构造一个**交换器**，交换相邻两个元素，但是很明显需要 $k>1$ 且需要有一个额外的位置。

先把 $k=1$ 判掉，这时只能将 $a$ 中的数进行移动，所以需要将 $a$ 中的子序列 $e$ 移动到 $b$ 中的相应位置，此时判断方式即为 $a$ 有没有子序列 $e$。

再考虑 $k>1$ 的情况，此时可以用交换器，但是需要一个额外位置，不难发现有额外位置仅当 $tot<n$。

没有额外位置怎么办？首先是 $a=b$ 的情况直接判掉，否则需要牺牲一个位置，最后牺牲掉的位置必须直接从其它数复制过去。最后一步能够直接复制过去的，仅当存在 $b_i=b_j$ 且 $|i-j| \le k,i\ne j$，这个很好判。

时间复杂度 $O(n)$。

吃了三罚，还不是因为自己不够努力。

```cpp
const int N = 2.5e5 + 5;
int n, k, a[N], b[N], c[N];
int e[N], tot;
vector<int> f[N];
void solve() {
	cin >> n >> k;
	FOR(i, 1, n) cin >> a[i];
	FOR(i, 1, n) cin >> b[i];
	FOR(i, 1, n) c[i] = 0;
	FOR(i, 1, n) c[a[i]]++;
	FOR(i, 1, n) if(!c[b[i]]) {
		cout << "No" << endl;
		return;
	}
	tot = 0;
	FOR(i, 1, n) if(b[i] != b[i - 1]) e[++tot] = b[i];
	if(k == 1) {
		int p = 0;
		FOR(i, 1, n) if(p < tot && a[i] == e[p + 1]) p++;
		cout << (p == tot ? "Yes" : "No") << endl; 
		return;
	}
	bool ok = 1;
	FOR(i, 1, n) if(a[i] != b[i]) ok = 0;
	if(ok || tot < n) {
		cout << "Yes" << endl;
		return;
	}
	FOR(i, 1, n) f[i].clear();
	FOR(i, 1, n) f[b[i]].push_back(i);
	FOR(i, 1, n) if(SZ(f[i]) > 1) {
		REP(j, SZ(f[i]) - 1) {
			if(f[i][j + 1] - f[i][j] <= k) {
				cout << "Yes" << endl;
				return;
			}
		}
	}
	cout << "No" << endl;
}
```

---

### 题解 2：题解：AT_arc183_b [ARC183B] Near Assignment

- 作者：小超手123（UID 490978）
- 发布时间：2024-08-26 10:55
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/oy5wlb0y

### 分析：

做法参考了官方题解。

首先特判 $A=B$ 的情况。其次如果 $B$ 中存在了在 $A$ 中没有出现的数字，直接输出“No”。

时光倒流，将操作改为选择相同的 $B_{i},B_{j}(|i-j| \le K)$。然后把 $B_{i}$ 变成 $\ast$（$\ast$ 代表万能数字）。

如果一次都操作不了，直接输出“No”。否则任意操作一次，因此接下来默认 $B$ 中至少存在一个 $\ast$。

可以发现，$B$ 的两个相邻的位置可以互相交换。原因如下：

- 当 $B$ 中存在 $\ast x$ 的情况，把 $\ast$ 变成 $x$，然后操作一次变成 $x \ast$。因此 $\ast$ 可以任意移动。

- 当 $B$ 中存在 $xy$ 的情况，先调一个 $\ast$ 过来，变成 $\ast xy$，然后 $\ast xy(yxy) \to yx \ast$。不过需要满足 $k \ge 2$，因此最后要特判 $k=1$ 的情况。

接下来只需要把 $B$ 中相同的元素放在一堆 $xxx$，操作成 $x\ast \ast$。然后把 $B$ 中非 $\ast$ 的匹配到 $A$，剩下的 $\ast$ 直接变。所以直接输出“Yes”。

如果 $k=1$，分别把 $A,B$ 相邻的相同的元素合并成一个，操作后称为 $A{'},B^{'}$。那么 $A$ 能操作成 $B$ 当且仅当 $B^{'}$ 是 $A^{'}$ 的子序列。原因是显然的。

时间复杂度 $O(Tn)$。

### 代码：

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 300005
using namespace std;

int T, n, k;
int a[N], b[N], A[N], B[N];
vector<int>p[N];
bool z[N];
void Sol() {
    cin >> n >> k;
    for(int i = 1; i <= n; i++) cin >> a[i];
    for(int i = 1; i <= n; i++) cin >> b[i];
    bool flag = 1;
    for(int i = 1; i <= n; i++)
        if(a[i] != b[i]) {
            flag = 0;
            break;
        }
    if(flag) {
        cout << "Yes" << endl;
        return;
    }
    if(k == 1) {
        int cnt1 = 0, cnt2 = 0;
        for(int i = 1; i <= n; i++) {
            if(a[i] != a[i - 1]) A[++cnt1] = a[i];
            if(b[i] != b[i - 1]) B[++cnt2] = b[i];
        }
        int now = 0;
        for(int i = 1; i <= cnt1; i++) {
            if(A[i] == B[now + 1]) {
                now++;
                if(now == cnt2) break;
            }
        }
        if(now == cnt2) cout << "Yes" << endl;
        else cout << "No" << endl;
    }
    else {
        for(int i = 1; i <= n; i++) p[i].clear(), z[i] = 0;
        for(int i = 1; i <= n; i++) z[a[i]] = 1;
        for(int i = 1; i <= n; i++) {
            if(!z[b[i]]) {
                cout << "No" << endl;
                return;
            }
            p[b[i]].push_back(i);
        }
        for(int i = 1; i <= n; i++) {
            int len = p[i].size();
            for(int j = 0; j < len - 1; j++)
                if(p[i][j + 1] - p[i][j] <= k) {
                    cout << "Yes" << endl;
                    return;
                }
        }
        
        cout << "No" << endl;
    }
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);

    cin >> T;
    while(T--) Sol();

    return 0;
}
```

---

### 题解 3：题解：AT_arc183_b [ARC183B] Near Assignment

- 作者：Take_A_Single_6（UID 305895）
- 发布时间：2024-09-14 23:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6oa3b6mi

好神秘的题。  
第一眼看过去没啥想法，参考了别的题解。  
这道题的切入点就是观察到如果 $k>1$ 且有一个位置可以随便用就可以交换相邻的两个数，推广一下我们就可以任意排列 $A$ 序列，然后针对这个性质补充其他情况就可以了。  
- 显然我们不可能得到 $A$ 序列中不存在的字符，所以我们先用桶判掉这种情况。
- 显然对于重复的一段序列我们可以由一个字符复制，那么我们可以将序列 $B$ 缩成序列 $B'$，当 $k = 1$ 时判断 $B'$ 是否是 $A$ 的子序列即可。
- 显然两个序列一样是可以的。
- 显然 $\lvert B' \rvert < \lvert B \rvert$ 时肯定有位置是可以随便用的，如果一个位置的字符可以由另一个位置复制过来那么这个位置也可以随便用。

代码不难写，注意多测清空。

```cpp
#include<bits/stdc++.h>
#define int long long
#define db double
#define maxn 1000005
#define mod 998244353
#define fir first
#define sec second
#define pr pair<int,int>
#define mk make_pair
#define inf 10000000000000000
using namespace std;
inline int read()
{
    int SS=0,WW=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
	{
        if(ch=='-')WW=-1;
        ch = getchar();
    }
    while(ch>='0'&&ch<='9')
	{
        SS=(SS<<1)+(SS<<3)+(ch^48);
        ch=getchar();
    }
    return SS*WW;
}
inline void write(int XX)
{
    if(XX<0)putchar('-'),XX=-XX;
    if(XX>9)write(XX/10);
    putchar(XX% 10 + '0');
}
int n,k,T,ans,a[maxn],b[maxn],c[maxn],sub[maxn],cnt;
bool ok;
vector<int>pos[maxn];
signed main()
{
	for(T=read();T;T--)
	{
		n=read(),k=read(),ok=1,cnt=0;
		for(int i=1;i<=n;i++)a[i]=read(),c[a[i]]++;
		for(int i=1;i<=n;i++)b[i]=read();
		for(int i=1;i<=n;i++)
			if(!c[b[i]])
			{
				ok=0,puts("No");
				break;
			}//判断得不到某个字符的情况
		for(int i=1;i<=n;i++)c[a[i]]--;//用a[i]清空桶，避免多测超时
		if(!ok)continue;
		for(int i=1;i<=n;i++)if(b[i]!=b[i-1])sub[++cnt]=b[i];//缩成B'
		if(k==1)//特判k=1
		{
			int s=1;
			for(int i=1;i<=n;i++)if(s<=cnt&&a[i]==sub[s])s++;
			puts(s>cnt?"Yes":"No");
			continue;
		}
		for(int i=1;i<=n;i++)if(a[i]!=b[i])ok=0;
		if(ok||cnt<n)//一样或者缩段了
		{
			puts("Yes");
			continue;
		}
		for(int i=1;i<=n;i++)pos[i].clear();
		for(int i=1;i<=n;i++)pos[b[i]].push_back(i);
		for(int i=1;i<=n&&!ok;i++)
			for(int j=0;j<(int)pos[i].size()-1;j++)
				if(pos[i][j+1]-pos[i][j]<=k)//判断能不能从另一个位置得到
				{
					puts("Yes"),ok=1;
					break;
				}
		if(!ok)
		puts("No");
	}
    return 0;
}
```

---

### 题解 4：题解：AT_arc183_b [ARC183B] Near Assignment

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-11-26 17:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a716zig7

妙妙题。

***
先将 B 缩起来（颜色段缩成一个点），判掉颜色集不包含等显然的情况。

接下来处理 $k=1$。我们发现操作只能将颜色向两边推，不能改变顺序。则可行条件是 A 存在一个字串与缩小后 B 串相等。

如果 $k\ge 2$，考虑有连续的三个数 abc，可以通过操作产生 aab，baa。设 c 是无用的，则可以将与其相邻的两个数交换，也可以自己穿过两个数而不交换位置。

若缩小后 B 串长度小于 $n$，则答案一定可以。因为我们可以先构造出一个乱序的 B 串，然后用空着的位置排序。若等于 $n$，为了将 A 串排成 B 串的顺序，至少也得破坏一个点的数值。那个点需要在排序结束后用旁边相同颜色的点染回来。

```cpp
/*

		2025.11.26

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
const int MAXN=500005,inf=0x3f3f3f3f;
int n,a[MAXN],b[MAXN],tb[MAXN],tot,k;
map<int,int>vis,lst;
void solve(){
	vis.clear();lst.clear();
	cin>>n>>k;bool flag=1;tot=0;
	for(int i=1;i<=n;i++)cin>>a[i],vis[a[i]]=1,lst[a[i]]=-inf;
	for(int i=1;i<=n;i++)cin>>b[i];
	for(int i=1;i<=n;i++)if(a[i]!=b[i])flag=0;
	if(flag){cout<<"Yes\n";return ;}
	for(int i=1;i<=n;i++)if(b[i]!=b[i-1])tb[++tot]=b[i];
	for(int i=1;i<=n;i++)if(vis.find(b[i])==vis.end()){cout<<"No\n";return ;}
	if(k==1){
		int l=1;
		for(int i=1;i<=n;i++)if(l<=tot&&a[i]==tb[l])l++;
		if(l==tot+1)cout<<"Yes\n";
		else cout<<"No\n";
		return ;
	}
	if(tot==n){
		for(int i=1;i<=n;i++){
			if(i-lst[b[i]]<=k){cout<<"Yes\n";return ;}
			lst[b[i]]=i;
		}
		cout<<"No\n";
	}
	else cout<<"Yes\n";
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
	return 0;
}

```

---

### 题解 5：AT_arc183_b [ARC183B] Near Assignment

- 作者：Kingna（UID 411727）
- 发布时间：2025-10-16 10:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lfx15jfa

### AT_arc183_b [ARC183B] Near Assignment

注意到我们可以倒着做。倒着做意味着选择 $i,j$ 满足 $|i-j|\leq k$ 且 $a_i=a_j$，将其中一个变成 $?$，其中 $?$ 可以在想要的时候被替换成任意字符。

我们注意到，当 $B$ 数组中存在 $?$ 时，$B$ 数组相邻字符可以被随意交换。因为 $?x$ 可以变成 $x?$，意味着 $?$ 可以随意移动。

同时 $xy$ 可以借一个 $?$，使得 $?xy\to yxy \to yx? \to ?yx$。（这里需要满足 $k\geq 2$）

因此，当 $B$ 中数组中的数全在 $A$ 数组中出现过且 $B$ 中存在 $?$（意味着存在两个相同的数距离 $\leq K$）且 $k\geq 2$ 时：那么 $B$ 数组中的相同的数可以只剩下一个，其他的全是问号，则 $B$ 一定可以变成 $A$。

我们再考虑其他情况，若 $B$ 中数组中的数有在 $A$ 数组没出现的，就是无解。若 $B$ 数组中不存在 $?$，意味着 $A=B$ 才有解，可以特判。若 $k=1$，直接特殊处理。

::::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)

const int N = 3e5 + 5;

int T, n, k, a[N], b[N], flg = 0;
int A[N], B[N], at, bt;
vector<int> p[N];

signed main() {
  cin >> T;
  while (T--) {
    cin >> n >> k;
    _for(i, 1, n) cin >> a[i];
    _for(i, 1, n) cin >> b[i], p[b[i]].push_back(i);
    flg = 1;
    _for(i, 1, n) flg &= (a[i] == b[i]);
    if (flg == 1) puts("Yes");
    else {
      unordered_map<int, int> vis;
      _for(i, 1, n) vis[a[i]] = 1; int ff = 0;
      _for(i, 1, n) {
        if (!vis[b[i]]) ff = 1;
      }
      if (ff == 1) puts("No");
      else {
        if (k == 1) {
          at = bt = 0;
          _for(i, 1, n) {
            if (a[i] != a[i - 1]) A[++at] = a[i];
            if (b[i] != b[i - 1]) B[++bt] = b[i]; 
          } 
          int l = 1, flg = 0;
          _for(i, 1, bt) {
            while (l <= at && A[l] != B[i]) l++;
            if (l > at) flg = 1;
            l++;
          }
          if (flg == 1) puts("No");
          else puts("Yes");
        }
        else {
          int flg = 0;
          unordered_map<int, int> vv;
          _for(i, 1, n) {
            if (!vv[b[i]]) {
              int sz = p[b[i]].size();
              _for(j, 0, sz - 2) if (p[b[i]][j + 1] - p[b[i]][j] <= k) flg = 1;
              vv[b[i]] = 1;
            }
          }
          _for(i, 1, n) p[b[i]].clear();
          if (flg == 1) puts("Yes");
          else puts("No"); 
        }
      } 
    }
    _for(i, 1, n) p[b[i]].clear();
  }
}
```

---

### 题解 6：题解：AT_arc183_b [ARC183B] Near Assignment

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-10-23 16:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9bzfjm5g

以下对题目序列 $A,B$ 做名称小写操作。\
我看到这题第一眼操作不可逆直接放弃在 $b$ 上做逆操作，然后就寄掉了，感觉非常不可做。\
先把 $b$ 中存在 $a$ 中没有的数判掉。\
把 $k=1$ 判掉，此时应该是值只能拓展，于是 $b$ 把连续段压缩后是 $a$ 的子序列是充要条件。\
$k\ge 2$ 时，考虑逆操作，条件就是两个数相等，然后把 $aa\to a*$，$*$ 为任意数，显然这个东西可以相邻交换，然后可以这样 $*ab\to ba*$，交换两个数，根据冒泡排序可知若存在这样的 $*$ 则一定有解。\
考虑逆推来证明正确性，最后 $*$ 的位置作为起点，在 $a$ 把这个位置覆盖，就有两两相等这个条件，于是逆推就显然正确（其实从 $a$ 的角度来说 $*$ 并不是任意数，它在 $b$ 序列和某数交换的时候被决定数值）。\
因为 $*$ 是被覆盖的数，所以 $b$ 中若有两个相同的数距离 $\le k$ 则可以废掉一个，没有的话就发现无论如何都动不了，判 $a=b$ 即可。\
只看理论可能有点难懂，举个例子之后逆推就好懂很多了。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2.5e5+50;
int T,n,k,a[N],b[N],c[N],d[N],lst[N];
bool solve(){
	cin>>n>>k;
	int mind=1e9;
	fill(c+1,c+1+n,0);
	fill(lst+1,lst+1+n,-1);
	for(int i=1;i<=n;i++){
		cin>>a[i];
		c[a[i]]++;
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
		if(lst[b[i]]!=-1){
			mind=min(mind,i-lst[b[i]]);
		}
		lst[b[i]]=i;
	}
	for(int i=1;i<=n;i++){
		if(!c[b[i]]){
			return false;
		}
	}
	if(k==1){
		int tot=0,pre=0;
		for(int i=1;i<=n;i++){
			int j=i;
			while(j<n&&b[i]==b[j+1])j++;
			d[++tot]=b[i=j];
		}
		for(int i=1;i<=n;i++){
			if(d[pre+1]==a[i])pre++;
			if(pre==tot)break;
		}
		return pre==tot;
	}
	if(mind<=k)return true;
	for(int i=1;i<=n;i++){
		if(a[i]!=b[i]){
			return false;
		}
	}
	return true;	
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--){
		if(solve()){
			cout<<"Yes\n";
		}else{
			cout<<"No\n";
		}
	}
}
```

---

