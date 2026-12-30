# AT_abc483_e [ABC483E] Typo Pairs

- 难度：提高+/省选−（difficulty=4）
- 标签：字符串, 数学, 容斥原理
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc483_e

## 题目描述

给定 $ N $ 个长度均为 $ M $ 的字符串，每个字符串都由小写英文字母组成。第 $ i $ 个字符串 $ (1\leq i\leq N) $ 记为 $ S_i $。

求满足下列条件的整数对 $ (i,j) $（$ 1\leq i < j \leq N $）的数量。

- $ S_i $ 和 $ S_j $ 的汉明距离不超过 $ 2 $。

对于两个长度均为 $ k $ 的字符串 $ A $ 和 $ B $，它们的汉明距离是满足 $ 1\leq i\leq k $ 且两个字符串的第 $ i $ 个字符不同的整数 $ i $ 的个数。例如，`abc` 和 `bac` 的汉明距离为 $ 2 $，`atcoder` 和 `contest` 的汉明距离为 $ 7 $。

## 输入格式

从标准输入读入数据，格式如下：

> $ N $ $ M $  
> $ S_1 $  
> $ S_2 $  
> $ \vdots $  
> $ S_N $

## 输出格式

输出满足条件的整数对 $ (i,j) $（$ 1\leq i < j \leq N $）的数量。

## 样例

### 样例输入 #1

```text
3 3
abc
abd
bac
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
9 5
aaaaa
aaaaa
aaaab
aaaba
aaabb
aabaa
aabab
aabba
aabbb
```

### 样例输出 #2

```text
31
```

## 提示

### 样例 1 解释

- $ S_1= $ `abc` 和 $ S_2= $ `abd` 的汉明距离为 $ 1 $。
- $ S_1= $ `abc` 和 $ S_3= $ `bac` 的汉明距离为 $ 2 $。
- $ S_2= $ `abd` 和 $ S_3= $ `bac` 的汉明距离为 $ 3 $。

因此，满足条件的整数对有 $ 2 $ 个，分别为 $ (i,j)=(1,2) $ 和 $ (1,3) $，所以输出 $ 2 $。

### 样例 2 解释

同一个字符串可能出现多次。

### 数据范围

- $ 2 \leq N \leq 2\times 10^5 $。
- $ 2 \leq M \leq 6 $。
- $ N $ 和 $ M $ 均为整数。
- $ S_i $ 是由小写英文字母组成的长度为 $ M $ 的字符串。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：AT_abc483_e 题解

- 作者：lonys（UID 1629089）
- 发布时间：2026-11-08 21:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/t15bq3qg

## AT_abc483_e 题解

### 分析

假设我们知道了两个字符串哪些位置不同，如何判断剩下的位置全部相同呢？

显然，我们可以将不同的位置全部修改成相同的字符，再判断是否相等即可。

进行分类讨论，显然，符合要求的汉明距离只有 $0$ 或 $1$ 或 $2$。

对于修改后的字符串，用哈希表统计出现次数 $c_i$，那么对数就是 $c_i\choose 2$，即 $\frac{c_i\times(c_i-1)}{2}$。

显然，可以枚举哪些位置不同，进行修改，然后用上述方法进行统计。

那么我们需要将他们进行去重。

- 如果有 $0$ 个位置不同，则不需要去重。
- 如果有 $1$ 个位置不同，那么 $0$ 个位置不同的会被多算，每一对字符串会被多算 $m$ 次。
- 如果有 $2$ 个位置不同，分两种情况：
  - $0$ 个位置不同的，每一对会被多算 $\frac{m(m-1)}{2}$ 次。
  - $1$ 个位置不同的，每一对会被多算 $m-1$ 次。

这样，我们就得到了每个汉明距离的对数，相加即可。

### 代码实现

::::success[[参考代码](https://atcoder.jp/contests/abc483/submissions/80682906)]{open}
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m;
int c0,c1,c2;
string s[200010];
string t[200010];
inline int count(){
	int ans=0;
	unordered_map<string,int>mp;
	for(int i=1;i<=n;i++){
		mp[t[i]]++;
	}
	for(auto i:mp){
		ans+=i.second*(i.second-1)/2;
	}
	return ans;
}
signed main(){
	cin.tie(0)->sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>s[i];
		s[i]=' '+s[i];
		t[i]=s[i];
	}
	c0=count();
	for(int i=1;i<=m;i++){
		for(int j=1;j<=n;j++){
			t[j]=s[j];
			t[j][i]='z';
		}	
		c1+=count();
	}
	for(int i=1;i<=m;i++){
		for(int j=i+1;j<=m;j++){
			for(int k=1;k<=n;k++){
				t[k]=s[k];
				t[k][i]='z';
				t[k][j]='z';
			}
			c2+=count();
		}
	}
 	c1-=c0*m;
	c2-=c0*m*(m-1)/2;
	c2-=c1*(m-1);
	cout<<c0+c1+c2;
	return 0;
}
```
::::

---

### 题解 2：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：Guagua111（UID 937859）
- 发布时间：2026-11-10 11:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/7iih565s

#### [题目传送门](https://atcoder.jp/contests/abc483/tasks/abc483_e)

## 思路

一个比较简单的做法。

直接 $\mathcal O(n^2)$ 枚举显然会超时，于是我们研究一下这个汉明距离。

因为题目要求的汉明距离都 $\le 2$，所以我们只考虑 $0, 1, 2$ 三种距离。对于两个字符串，若他们汉明距离为 $0$，则他们应该完全相同，如下面例子：

```
abc
||（两个字符串相同）
abc
```

若汉明距离为 $1$，也就是恰好一个位置的字符不同，我们可以看作是把这个位置的字符删掉后完全相同，例如：

```
ship => shp（删除第三位 'i'）
        ||
shop => shp（删除第三位 'o'）
```

同理，为 $2$ 就是恰好两个位置的字符不同，于是我们可以将这两个位置的字符都删去：

```
foot => ft（删除第二，三位 'oo'）
        ||
feat => ft（删除第二，三位 'ea'）
```

于是我们就可以很快地想到写一个专门用来求有多少对字符串的距离恰好为 $0, 1, 2$ 的函数 `count(x, y)`，统计删去 $x$ 和 $y$ 这两个位置后有多少字符串相同。

```cpp
//n, m, s[] 分别用来存储题目中的 n, m 与题目输入的 n 个字符串
unordered_map<string, int> mp;

int count(int x, int y) {
    mp.clear(); //因为后续可能多次调用，先清空
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        string t; //开一个临时变量记录删位后字符串
        for (int j = 1; j <= m; j++) {
            if (j == x || j == y) continue;
            t += s[i][j]; //只追加未被删除的位置
        }
        ans += mp[t]; //与前面 mp[t] 个字符串产生字符串对
        mp[t]++; //自己加入 mp[t]
    }
    return ans;
}
```

一次调用平均时间 $O(nm)$。

若我们分别记录 $w_0, w_1, w_2$ 分别表示表示距离为 $0, 1, 2$ 的字符串对数，那么我们就可以用上文所示函数将这三个量求出来：

```cpp
int w0 = count(-1, -1), w1 = 0, w2 = 0; //count(-1, -1) 即不删除任何位置
for (int i = 1; i <= m; i++) w1 += count(i, -1); //count(i, -1) 即只删除 i
for (int i = 1; i < m; i++) {
    for (int j = i + 1; j <= m; j++) { //m^2 循环删位
        w2 += count(i, j);
    }
}
```

到这里其实就没有剩下多少代码了。

接下来我们便可以输出 `w2` 了……吗？

不，因为有些字符串可能被重复统计了，例如：

```
abc
adc
```

这个字符串被 $w_1$ 统计一次，然后又被 $w_2$ 统计了两次（`a = a` 和 `c = c`）。

所以我们还需要一些简单的操作来处理重复。我们大可以列一个表来记录不同距离带来的贡献。

| 汉明距离为多少  | 对 $w_0$ 的贡献 | 对 $w_1$ 的贡献 | 对 $w_2$ 的贡献 |                             原因                             |
| :-------------: | :-------------: | :-------------: | :-------------: | :----------------------------------------------------------: |
| $\bold {\ge 3}$ |       $0$       |       $0$       |       $0$       |                          完全不合法                          |
|    $\bold 2$    |       $0$       |       $0$       |       $1$       |                  显然只给 $w_2$ 贡献了一个                   |
|    $\bold 1$    |       $0$       |       $1$       |     $m - 1$     | 给 $w_1$ 贡献一个，对于 $w_2$，只要选中那一个不相同的位置，剩下的 $m - 1$ 个位置怎么选都可以 |
|    $\bold 0$    |       $1$       |       $m$       | $\binom{m}{2}$  | $w_0$ 只计算一次，$w_1$ 会统计删除任意 $m$ 个位置的情况，在 $m$ 个位置中删去任意两个都会对 $w_2$ 产生贡献 |

现在我们想要把上面的汉明距离 $\le 2$ 的部分全部变成 $1$。我们发现这个事情类似于解一个三元一次方程组，贡献相当于系数，而我们的目标相当于每个式子的值为 $1$，于是我们就可以来“解方程”。设最终计算答案的式子为：
$$
Ans = aw_0 + bw_1 + cw_2
$$

#### 解出 $c$

考虑汉明距离为 $2$ 的情形：
$$
c = 1
$$

#### 解出 $b$

考虑汉明距离为 $1$ 的情形：
$$
b + (m - 1)c = 1
$$
代入 $c = 1$：
$$
b = -(m + 2)
$$


#### 解出 $a$

考虑汉明距离为 $0$ 的情形：
$$
a + mb + \binom{m}{2}c = 1
$$
展开组合数，代入 $b = -(m - 2), c = 1$：

$$
a - m(m - 2) + \frac{1}{2}m(m - 1) = 1 \\
a - m^2 + 2m + \frac{1}{2}m^2 - \frac{1}{2}m = 1 \\
a - \frac{1}{2}m^2 + \frac{3}{2}m = 1 \\
a = \frac{1}{2}m^2 - \frac{3}{2}m + 1 \\
2a = m^2 - 3m + 2
$$
我们对 $m^2 - 3m + 2$ 因式分解得：
$$
2a = (m - 1)(m - 2) \\
a = \frac{(m - 1)(m - 2)}{2} = \binom{m - 1}{2}
$$
当然，如果你并不熟悉因式分解，你也可以直接用原式 $a = \frac{1}{2}(m^2 - 3m + 2)$。



综上，我们得到：
$$
Ans = \binom{m - 1}{2}w_0 - (m - 2)w_1 + w_2
$$

#### 用 $m = 4$ 验证一下

此时 $\binom{m - 1}{2} = \binom{3}{2} = 3$，$(m - 2) = 2$，公式为：
$$
Ans = 3w_0 - 2w_1 + w_2
$$


- 距离为 $0$，$Ans = 3 - 2 \times 4 + \binom{4}{2} = 3 - 8 + 6 = 1$。
- 距离为 $1$，$Ans = -2 + (4 - 1) = 1$。
- 距离为 $2$，$Ans = 1$。
- 距离 $\ge 3$，$Ans = 0$。

完美！

于是：

```cpp
int ans = w2 - (m - 2) * w1 + (m - 1) * (m - 2) / 2 * w0;
cout << ans;
```

即可 AC。

**时间复杂度**：$\mathcal O(nm^3)$

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n, m;
string s[200005];
unordered_map<string, int> mp;

int count(int x, int y) {
    mp.clear(); //因为后续可能多次调用，先清空
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        string t; //开一个临时变量记录删位后字符串
        for (int j = 1; j <= m; j++) {
            if (j == x || j == y) continue;
            t += s[i][j]; //只追加未被删除的位置
        }
        ans += mp[t]; //与前面 mp[t] 个字符串产生字符串对
        mp[t]++; //自己加入 mp[t]
    }
    return ans;
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        cin >> s[i];
        s[i] = " " + s[i]; //0-index to 1-index
    }
    int w0 = count(-1, -1), w1 = 0, w2 = 0; //count(-1, -1) 即不删除任何位置
    for (int i = 1; i <= m; i++) w1 += count(i, -1); //count(i, -1) 即只删除 i
    for (int i = 1; i < m; i++) {
        for (int j = i + 1; j <= m; j++) { //m^2 循环删位
            w2 += count(i, j);
        }
    }
    int ans = w2 - (m - 2) * w1 + (m - 1) * (m - 2) / 2 * w0; //上文推出来的公式
    cout << ans;
    return 0;
}
```

---

### 题解 3：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：_硕学鸿儒_（UID 1373513）
- 发布时间：2026-11-10 19:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/twfsshf4

## 思路

可以枚举有 $C_n^{m - 2}$ 的所有可能性，求出 $m - 2$ 个位置相等的字符串的个数，设每个枚举的位置相同，字符相同的点的个数为 $cnt$，则有 $(cnt - 1) + (cnt - 2) + \dots + 1$ 种组合，化简为 $\frac{cnt \cdot (cnt - 1)}{2}$。但是有重复相加的，就是令两个字符串的下标分别为 $i, j$，满足 $1 \le i \le n,i + 1 \le j \le n$，对于 $1 \le k \le m$ 满足 $S_{i, k} \neq S_{j,k}$ 的个数不大于 $1$，这样的字符串就是相加多了的，需要减去多的部分，也就是 $m - 2$ 个搭配的可能数，最后加上多减去的部分，为 $\frac{(m - 1)\cdot (m - 2)}{2}$ 个相同的字符串个数可能值。

## *Code*

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long

string s[200005];

vector<int> a;

bool nxt(int n, int k)
{
    int i = k - 1;
    while(i >= 0 && a[i] == n - k + i) i--;
    if(i < 0) return false;
    a[i]++;
    for(int j = i + 1; j < k; j++)
        a[j] = a[j - 1] + 1;
    return true;
}

map<string, int> mp;

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    
    int n, m;
    cin >> n >> m;
    for(int i = 1; i <= n; i++)
        cin >> s[i], mp[s[i]]++;
    
    //由于不太可能直接定义 m - 1 维的数组，由于 m 很小，我们可以直接枚举 m 的所有可能性
    if(m == 6)
    {
        a.resize(4);
        for(int i = 0; i < 4; i++) a[i] = i;
        vector<vector<vector<vector<vector<int> > > > > cnt1;
        vector<vector<vector<vector<int> > > > cnt2;
        cnt1.resize(26, vector<vector<vector<vector<int> > > >(26, vector<vector<vector<int> > >(26, vector<vector<int> >(26, vector<int>(26, 0)))));
        cnt2.resize(26, vector<vector<vector<int> > >(26, vector<vector<int> >(26, vector<int>(26, 0))));
        int sum = 0;
        do
        {
            for(int i = 1; i <= n; i++) cnt2[s[i][a[0]] - 'a'][s[i][a[1]] - 'a'][s[i][a[2]] - 'a'][s[i][a[3]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++) for(int k = 0; k < 26; k++) for(int l = 0; l < 26; l++)
                sum += (cnt2[i][j][k][l] - 1) * cnt2[i][j][k][l] / 2, cnt2[i][j][k][l] = 0;
        }
        while(nxt(6, 4));
        a.resize(5);
        for(int i = 0; i < 5; i++) a[i] = i;
        do
        {
            for(int i = 1; i <= n; i++) cnt1[s[i][a[0]] - 'a'][s[i][a[1]] - 'a'][s[i][a[2]] - 'a'][s[i][a[3]] - 'a'][s[i][a[4]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++) for(int k = 0; k < 26; k++) for(int l = 0; l < 26; l++) for(int mm = 0; mm < 26; mm++)
                sum -= (cnt1[i][j][k][l][mm] - 1) * cnt1[i][j][k][l][mm] * 2, cnt1[i][j][k][l][mm] = 0; //把除以 2 抵消了，变为乘 2
        }
        while(nxt(6, 5));

        for(auto [str, cnt] : mp)
            sum += 10 * cnt * (cnt - 1) / 2;

        cout << sum << '\n';
    }
    if(m == 5)
    {
        a.resize(3);
        for(int i = 0; i < 3; i++) a[i] = i;
        vector<vector<vector<vector<int> > > > cnt1;
        vector<vector<vector<int> > > cnt2;
        cnt1.resize(26, vector<vector<vector<int> > >(26, vector<vector<int> >(26, vector<int>(26, 0))));
        cnt2.resize(26, vector<vector<int> >(26, vector<int>(26, 0)));
        int sum = 0;
        do
        {
            for(int i = 1; i <= n; i++) cnt2[s[i][a[0]] - 'a'][s[i][a[1]] - 'a'][s[i][a[2]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++) for(int k = 0; k < 26; k++)
                sum += (cnt2[i][j][k] - 1) * cnt2[i][j][k] / 2, cnt2[i][j][k] = 0;
        }
        while(nxt(5, 3));
        a.resize(4);
        for(int i = 0; i < 4; i++) a[i] = i;
        do
        {
            for(int i = 1; i <= n; i++) cnt1[s[i][a[0]] - 'a'][s[i][a[1]] - 'a'][s[i][a[2]] - 'a'][s[i][a[3]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++) for(int k = 0; k < 26; k++) for(int l = 0; l < 26; l++)
                sum -= (cnt1[i][j][k][l] - 1) * cnt1[i][j][k][l] / 2 * 3, cnt1[i][j][k][l] = 0;
        }
        while(nxt(5, 4));

        for(auto [str, cnt] : mp)
            sum += 6 * cnt * (cnt - 1) / 2;

        cout << sum << '\n';
    }
    if(m == 4)
    {
        a.resize(2);
        for(int i = 0; i < 2; i++) a[i] = i;
        vector<vector<vector<int> > > cnt1;
        vector<vector<int> > cnt2;
        cnt1.resize(26, vector<vector<int> >(26, vector<int>(26, 0)));
        cnt2.resize(26, vector<int>(26, 0));
        int sum = 0;
        do
        {
            for(int i = 1; i <= n; i++) cnt2[s[i][a[0]] - 'a'][s[i][a[1]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++)
                sum += (cnt2[i][j] - 1) * cnt2[i][j] / 2, cnt2[i][j] = 0;
        }
        while(nxt(4, 2));
        a.resize(3);
        for(int i = 0; i < 3; i++) a[i] = i;
        do
        {
            for(int i = 1; i <= n; i++) cnt1[s[i][a[0]] - 'a'][s[i][a[1]] - 'a'][s[i][a[2]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++) for(int k = 0; k < 26; k++)
                sum -= (cnt1[i][j][k] - 1) * cnt1[i][j][k], cnt1[i][j][k] = 0; //除以 2 和乘 2 抵消了
        }
        while(nxt(4, 3));

        for(auto [str, cnt] : mp)
            sum += 3 * cnt * (cnt - 1) / 2;

        cout << sum << '\n';
    }
    if(m == 3)
    {
        a.resize(1);
        for(int i = 0; i < 1; i++) a[i] = i;
        vector<vector<int> > cnt1;
        vector<int> cnt2;
        cnt1.resize(26, vector<int>(26, 0));
        cnt2.resize(26, 0);
        int sum = 0;
        do
        {
            for(int i = 1; i <= n; i++) cnt2[s[i][a[0]] - 'a']++;
            for(int i = 0; i < 26; i++)
                sum += (cnt2[i] - 1) * cnt2[i] / 2, cnt2[i] = 0;
        }
        while(nxt(3, 1));
        a.resize(2);
        for(int i = 0; i < 2; i++) a[i] = i;
        do
        {
            for(int i = 1; i <= n; i++) cnt1[s[i][a[0]] - 'a'][s[i][a[1]] - 'a']++;
            for(int i = 0; i < 26; i++) for(int j = 0; j < 26; j++)
                sum -= (cnt1[i][j] - 1) * cnt1[i][j] / 2, cnt1[i][j] = 0;
        }
        while(nxt(3, 2));

        for(auto [str, cnt] : mp)
            sum += cnt * (cnt - 1) / 2;

        cout << sum << '\n';
    }
    if(m == 2)
        cout << n * (n - 1) / 2 << '\n'; //所有字符串都能互相匹配

    return 0;
}
```

---

### 题解 4：AT_abc483_e 题解

- 作者：lsc_minxi（UID 1549479）
- 发布时间：2026-11-08 13:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/comdayur

先考虑一下怎么去处理汉明距离。

直接统计汉明距离恰好为 $0,1,2$ 的数量比较难，考虑统计汉明距离分别小于等于 $0,1,2$ 的数量在容斥。

注意到题目中 $m$ 很小，考虑将一个字符串的任意两位替换成特殊字符，这样一个字符串会衍生出 $\dbinom{m}{2}$ 个字符串。考虑到对于一个衍生串 $X_1$，设它的原串为 $Y_1$，设另一个于 $X_1$ 完全相同的衍生串为 $X_2$，它的原串 $Y_2$ 于 $Y_1$ 的汉明距离小于等于 $2$。

用一个桶维护替换后衍生出来的字符串的出现次数。设 $x$ 为桶中一个字符串的出现次数，设 $t_2=\sum x^2$。同理，通过将字符串的任意一位替换成特殊字符，再用同样的方法求出 $t_1$。

实际上 $t_2$ 与 $t_1$ 分别包含了汉明距离为 $2$ 或 $1$ 的有序字符串对 $(i,j)$（包含 $i=j$）的数量，但是还需要去重处理。

分别设 $c_0,c_1,c_2$ 表示汉明距离为 $0,1,2$ 的有序字符串对 $(i,j)$（包含 $i=j$）的数量，答案即为 $\dfrac{c_0+c_1+c_2-n}{2}$。

$c_0$ 直接用桶计数即可得到，根据容斥：

- 在 $t_1$ 中，汉明距离为 $0$ 的字符串对被算了 $m$ 次，所以 $c_1=t_1-mc_0$。
- 在 $t_2$ 中，汉明距离为 $0$ 的字符串对被算了 $\dbinom{m}{2}$ 次，而汉明距离为 $1$ 的字符串对被算了 $m-1$ 次，所以 $c_2=t_2-\dbinom{m}{2}c_0-(m-1)c_1$。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/hash_policy.hpp>
using namespace __gnu_pbds;
using namespace std;

#define ll long long 
#define the_end return 0;

const int N=2e5;

int n,m;
gp_hash_table<int,ll> mp1,mp2,mp3;
ll tot1,tot2,tot3;
//对应题解中的 t0,t1,t2，t0=c0
ll cnt1,cnt2,cnt3;
//对应题解中的 c0,c1,c2
ll ans;

int toint(string str){
	int num=0;
	for(auto x:str){
		num*=27;
		if(x=='#') num+=26;
		else num+=x-'a';
	}
	return num;
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);

	cin>>n>>m;
	for(int i=1;i<=n;i++){
		string str;
		cin>>str;
		mp1[toint(str)]++;
		for(int j=0;j<m;j++){
			char x=str[j];
			str[j]='#';
			mp2[toint(str)]++;
			for(int k=j+1;k<m;k++){
				char y=str[k];
				str[k]='#';
				mp3[toint(str)]++;
				str[k]=y;
			}
			str[j]=x;
		}
	}

	for(auto X:mp1){
		ll tis=X.second;
		tot1+=tis*tis;
	}

	for(auto X:mp2){
		ll tis=X.second;
		tot2+=tis*tis;
	}

	for(auto X:mp3){
		ll tis=X.second;
		tot3+=tis*tis;
	}

	cnt1=tot1;
	cnt2=tot2-cnt1*m;
	cnt3=tot3-(m*(m-1)/2)*cnt1-(m-1)*cnt2;

	cout<<(cnt1+cnt2+cnt3-n)/2;
	
	the_end
}

```
:::

---

### 题解 5：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：KinoHimari（UID 1280959）
- 发布时间：2026-11-13 13:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8c5g520h

注意到 $m$ 很小至多仅有 $6$，那么不妨考虑一个比较暴力的做法。

需要统计的 $s_i$ 和 $s_j$ 汉明距离至多为 $2$，也就是至少有 $m-2$ 位是一样的，考虑哈希。

具体来说，记 $c_2[i][j][x]$ 表示忽略第 $i$ 位和第 $j$ 位后，哈希值为 $x$ 的字符串个数。同理定义 $c_1[i][x]$ 和 $c_0[x]$。预处理这个的复杂度是 $O(nm^2)$。

然后开始统计，枚举每个串 $s_i$，尝试统计忽略 $s_{i, j}$ 和 $s_{i, k}$ 后与它相同的串个数。

但这样会有重复，比如汉明距离为 $0$ 的也会被算入距离为 $2$ 的里面。

那么考虑把多出来的这部分再减掉，具体来说：

* 每个距离为 $0$ 的串在距离为 $2$ 的串中总共被统计了 $\binom{m}{2}=\frac{m(m-1)}{2}$ 次，减掉 $\frac{m(m-1)}{2}-1$ 次，保留一次。
* 每个距离为 $1$ 的串在距离为 $2$ 的串中被统计了 $\binom{m-1}{1}=m-1$ 次，减掉 $m-2$ 次，保留一次。
* 还要注意距离为 $0$ 的串也在距离为 $1$ 的串中被统计了。所以忽略第 $j$ 位后与 $s_i$ 相同的串的个数实际上只有 $c_1[j][x]-c_0[x']$ 个，$x$ 和 $x'$ 分别为对应的哈希值。

注意 $c_0,c_1, c_2$ 的实现用 map 会 T 飞，所以只能用 unordered_map。

还要注意单模哈希会被卡，赛时不信邪结果吃了三发罚时。然后由于 umap 不支持对 pair 哈希，我采用的方式是把 $h_1,h_2$ 两个哈希值映射到 $h_1\times10^9+h_2$ 然后放进 umap。~~怎么感觉看上去这么蠢。~~

> ——这个 at 卡单模哈希，怎么这么坏。
>
> ——线上比赛不用双哈希你是人？
>
> ——……我以为只有 cf 要用……

通过记录：https://atcoder.jp/contests/abc483/submissions/80686751

```cpp
#include<bits/stdc++.h>
#define ll long long
#define st first
#define nd second
using namespace std;
namespace KinoHimari{
	const int N = 2e5 + 5, M = 10, B = 131, P1 = 998244353, P2 = 1e9 + 9, B2 = 1e9;
	int n, m; ll pw1[M], pw2[M];
	pair<ll, ll> h0[N], h1[N][M], h2[N][M][M];
	string s;
	unordered_map<ll, int> c0, c1[M], c2[M][M];
	int main(){
		cin >> n >> m;
		pw1[0] = pw2[0] = 1;
		for(int i = 1; i <= m; i++) pw1[i] = 1ll * pw1[i - 1] * B % P1, pw2[i] = 1ll * pw2[i - 1] * B % P2;
		for(int i = 1; i <= n; i++){
			cin >> s, s = " " + s;
			ll H1 = 0, H2 = 0;
			for(int j = 1; j <= m; j++){
				H1 = (1ll * H1 * B % P1 + s[j]) % P1;
				H2 = (1ll * H2 * B % P2 + s[j]) % P2;
			}
			c0[H1 * B2 + H2]++, h0[i] = {H1, H2};
			for(int j = 1; j <= m; j++){
				ll x1 = (H1 + P1 - 1ll * pw1[m - j] * s[j] % P1) % P1;
				ll x2 = (H2 + P2 - 1ll * pw2[m - j] * s[j] % P2) % P2;
				c1[j][x1 * B2 + x2]++, h1[i][j] = {x1, x2};
			}
			for(int j = 1; j <= m; j++)
				for(int k = j + 1; k <= m; k++){
					ll x1 = (H1 + P1 - 1ll * pw1[m - j] * s[j] % P1) % P1;
					ll x2 = (H2 + P2 - 1ll * pw2[m - j] * s[j] % P2) % P2;
					x1 = (x1 + P1 - 1ll * pw1[m - k] * s[k] % P1) % P1;
					x2 = (x2 + P2 - 1ll * pw2[m - k] * s[k] % P2) % P2;
					c2[j][k][x1 * B2 + x2]++, h2[i][j][k] = {x1, x2};
				}
		}
		ll ans = 0;
		for(int i = 1; i <= n; i++){
			for(int j = 1; j <= m; j++) for(int k = j + 1; k <= m; k++) ans += c2[j][k][h2[i][j][k].st * B2 + h2[i][j][k].nd] - 1;
			ans -= 1ll * (c0[h0[i].st * B2 + h0[i].nd] - 1) * (m * (m - 1) / 2 - 1);
			for(int j = 1; j <= m; j++) ans -= 1ll * (c1[j][h1[i][j].st * B2 + h1[i][j].nd] - c0[h0[i].st * B2 + h0[i].nd]) * (m - 2);
		}
		cout << ans / 2;
		return 0;
	}
}
int main(){ return KinoHimari :: main(); }
```

---

### 题解 6：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：L0_0（UID 1476569）
- 发布时间：2026-11-11 20:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l6z3rb3r

**这篇文章中，题中的字母都变成了小写字母。**

## 算法

本题需要求出有多少个 $1\le i<j\le n$ 使得 $s_i$ 和 $s_j$ 的汉明距离不超过 $2$。

对于汉明距离小于等于 $2$，首先考虑，对于 $1\le k<l\le m$，有多少个 $1\le i<j\le n$ 使得 $s_i$ 和 $s_j$ 的第 $x\ (x\ne k,l)$ 位字符相等，这时可以对于字符串，忽略第 $k,l$ 位，剩余的 $m-2$ 个字符，可以进行哈希，由于范围不超过 $26^{m-2}\le 26^4=456976$，可以使用多项式哈希，用数组存储，并且不会冲突。遍历这 $n$ 个字符串组成的序列，对于每一个字符串，计算它的哈希 $h$，然后可以查询，之前有多少个字符串，哈希也是 $h$，然后加到答案。

这里面将汉明距离小于等于 $1$ 的情况重复了，所以需要减去，对于索引 $k$ 之外的字符部分需要相同，那么依然需要计算哈希，范围不超过 $26^{m-1}\le 26^5=11881376$，依然可以使用数组存下。然后也是相同的遍历方法，对于遍历每一个字符串时，计算哈希 $h$，查询到之前的哈希为 $h$ 的字符串个数 $c$ 之后，需要将答案减去 $(m-2)c$，因为上一段中，包含 $k$ 的计数有 $m-1$ 次。

这个时候，汉明距离等于 $0$ 的字符串对数 $c$，也需要修正，具体的，需要对答案加上 $(m-2)(m-1)c/2$，因为第一次共计了 $m(m-1)/2$ 次，第二次又减去了 $m(m-2)$ 次，所以需要加上 $K$ 个 $c$，使得
$$m(m-1)/2-m(m-2)+K=1$$
成立，解得 $K=(m-2)(m-1)/2$，这就说明需要对答案加上 $(m-2)(m-1)c/2$，就能使得最终计算结果正确。

时间复杂度是 $\mathcal{O}\left(nm^3+nm\log n\right)$ 或 $\mathcal{O}\left(nm^3+{\lvert\Sigma\rvert}^{m-2}m^2+{\lvert\Sigma\rvert}^{m-1}m+nm\log n\right)$（取决于清空数组的方式），空间复杂度是 $\mathcal{O}\left(nm+{\lvert\Sigma\rvert}^{m-1}\right)$，其中 $\Sigma$ 是字符集，这里就是 $26$ 个小写字母组成的集合。

## 代码

下面是时间复杂度是 $\mathcal{O}\left(nm^3+{\lvert\Sigma\rvert}^{m-2}m^2+{\lvert\Sigma\rvert}^{m-1}m+nm\log n\right)$ 的实现。（[链接](https://atcoder.jp/contests/abc483/submissions/80764797)）

```c line-numbers
#include<stdio.h>
#include<stdlib.h>
#include<string.h>
int n, m, num[26*26*26*26*26], tmp=1;
char s[(int)2e5][7];
long long ans, c;
int cmp(const void *a, const void *b) {return memcmp(a, b, m);}

int main() {
    scanf("%d %d", &n, &m);
    for(int i=0;i<n;++i) scanf("%s", s[i]);
    for(int k=0;k<m;++k) for(int l=k+1;l<m;++l) {
        memset(num, 0, 26*26*26*26*sizeof(int));
        for(int i=0;i<n;++i){
            int h = 0;
            for(int j=0;j<m;++j) if (j!=k && j!=l) h = h * 26 + s[i][j] - 'a';
            ans += num[h];
            ++num[h];
        }
    }
    for(int k=0;k<m;++k) {
        memset(num, 0, sizeof(num));
        for (int i=0;i<n;++i) {
            int h=0;
            for (int j=0;j<m;++j) if (j!=k) h=h*26+s[i][j]-'a';
            ans -= (long long)(num[h]) * (m-2);
            ++num[h];
        }
    }
    qsort(s, n, 7, cmp);
    for(int i=1;i<n;++i){
        if (memcmp(s[i],s[i-1],m)) c += (long long)tmp*(tmp-1)/2, tmp=1;
        else ++tmp;
    }
    if (tmp) c += (long long)tmp*(tmp-1)/2;
    ans += c * (m-1) * (m-2) / 2;
    printf("%lld\n", ans);
}
```

下面是时间复杂度是 $\mathcal{O}\left(nm^3+nm\log n\right)$ 的实现。（[链接](https://atcoder.jp/contests/abc483/submissions/80764957)）

```c line-numbers
#include<stdio.h>
#include<stdlib.h>
#include<string.h>
int n, m, num[26*26*26*26*26], tmp=1;
int op[(int)2e5], ops;
char s[(int)2e5][7];
long long ans, c;
int cmp(const void *a, const void *b) {return memcmp(a, b, m);}

int main() {
    scanf("%d %d", &n, &m);
    for(int i=0;i<n;++i) scanf("%s", s[i]);
    for(int k=0;k<m;++k) for(int l=k+1;l<m;++l) {
        while (ops) --num[op[--ops]];
        for(int i=0;i<n;++i){
            int h = 0;
            for(int j=0;j<m;++j) if (j!=k && j!=l) h = h * 26 + s[i][j] - 'a';
            ans += num[h];
            ++num[h];
            op[ops] = h;
            ++ops;
        }
    }
    for(int k=0;k<m;++k) {
        while (ops) --num[op[--ops]];
        for (int i=0;i<n;++i) {
            int h=0;
            for (int j=0;j<m;++j) if (j!=k) h=h*26+s[i][j]-'a';
            ans -= (long long)(num[h]) * (m-2);
            ++num[h];
            op[ops] = h;
            ++ops;
        }
    }
    qsort(s, n, 7, cmp);
    for(int i=1;i<n;++i){
        if (memcmp(s[i],s[i-1],m)) c += (long long)tmp*(tmp-1)/2, tmp=1;
        else ++tmp;
    }
    if (tmp) c += (long long)tmp*(tmp-1)/2;
    ans += c * (m-1) * (m-2) / 2;
    printf("%lld\n", ans);
}
```

---

### 题解 7：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：zhangruotian（UID 1683313）
- 发布时间：2026-11-12 09:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/umz7d881

# 题目
[AT](https://atcoder.jp/contests/abc483/tasks/abc483_e)

# 思路
观察发现，$m$ 非常小，即每个字符串的长度都非常小。而且合法的一对字符串汉明距离不超过 $2$，说明这两个字符串最多有两个位置字符不同，那么我们可以枚举哪两个位置不同，然后去看剩下的位置是否相同，然后统计对数。

但是显然会得到比答案更大的答案。

我们令 $c_0$ 表示有多少对字符串汉明距离为 $0$，$c_1$ 表示有多少对字符串汉明距离**不超过** $1$。

然后我们发现 $c_1$ 里面包含了 $c_0$，然后 $c_1$ 里面多算了 $m$ 次 $c_0$，所以令 $p_1$ 表示有多少对字符串汉明距离**恰好**为 $1$。有：

$$
p_1=c_1-mc_0
$$

同样的，设 $c_2$ 表示有多少对字符串汉明距离**不超过** $2$。

经过观察，$c_0$ 在 $c_2$ 里面计算了 $\binom m 2$ 次，$p_1$ 在 $c_2$ 里面计算了 $m-1$ 次。那么令 $p_2$ 表示有多少对字符串汉明距离**恰好**为 $1$。有：

$$
p_2=c_2-\binom m 2 c_0-(m-1)p_1
$$

所以最终答案即为：

$$
p_2+p_1+c_0
$$

化简，得：

$$
c_2-(\binom m 2-1)c_0-(m-2)p_1
$$

完结撒花！

::::success[[AC记录](https://atcoder.jp/contests/abc483/submissions/80686787)]
```cpp
// Copyright 2026 (C) FFT_lg2
//All rights reserved
#include<bits/stdc++.h>
using namespace std;

#define int long long
template<class T>
void gmax(T &x,T y){x=max(x,y);}
template<class T>
void gmin(T &x,T y){x=min(x,y);}

void solve(){
    int n,m;cin>>n>>m;
    vector<string> s(n+1);
    for(int i=1;i<=n;i++) cin>>s[i],s[i]=' '+s[i];
    int ans1=0,ans2=0,ans0=0;
    for(int i=1;i<=m;i++){
        for(int j=i+1;j<=m;j++){
            vector<string> tmp(n+1);
            for(int k=1;k<=n;k++){
                //1~i-1 i+1~j-1 j+1~m
                //i-1-1+1 j-1-i-1+1 m-j-1+1
                //i-1 j-i-1 m-j
                if(i>=2) tmp[k]+=s[k].substr(1,i-1);
                if(j-i>=2) tmp[k]+=s[k].substr(i+1,j-i-1);
                if(m-j>=1) tmp[k]+=s[k].substr(j+1,m-j);
            }
            sort(tmp.begin()+1,tmp.end());
            int l=1,r=1;
            while(l<=n){
                while(r<=n&&tmp[r]==tmp[l]) r++;
                int len=r-l;
                ans2+=len*(len-1)/2,l=r;
            }
        }
    }
    for(int i=1;i<=m;i++){
        vector<string> tmp(n+1);
        for(int j=1;j<=n;j++){
            //1~i-1 i+1~m
            //i-1-1+1 m-i-1+1
            //i-1 m-i
            if(i>=2) tmp[j]+=s[j].substr(1,i-1);
            if(m-i>=1) tmp[j]+=s[j].substr(i+1,m-i);
        }
        sort(tmp.begin()+1,tmp.end());
        int l=1,r=1;
        while(l<=n){
            while(r<=n&&tmp[r]==tmp[l]) r++;
            int len=r-l;
            ans1+=len*(len-1)/2,l=r;
        }
    }
    sort(s.begin()+1,s.end());
    int l=1,r=1;
    while(l<=n){
        while(r<=n&&s[r]==s[l]) r++;
        int len=r-l;
        ans0+=len*(len-1)/2,l=r;
    }
    int p1=ans1-m*ans0;
    cout<<ans2-(m*(m-1)/2-1)*ans0-(m-2)*p1<<endl;
}

signed main(){
    cin.tie(0)->sync_with_stdio(0);
    solve();
}
```
::::

---

### 题解 8：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：banglee（UID 681292）
- 发布时间：2026-11-10 11:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/492bch43

数学题。

## 思路

注意到 $M \le 6$，所以做法显然与 $M$ 有关。

如果 $(i,j)$ 是一个合法对，那么 $S_i$ 与 $S_j$ 至多只有 $2$ 个字符是不同的，那可以把这个东西都搞成通配符。

我们设汉明距离为 $0,1,2$ 的点对数分别为 $C_0,C_1,C_2$。同时我们定义 $P_k(k \in \{0,1,2\})$ 表示在字符串中任选 $k$ 个位置替换为通配符后，所有相同模式串能够构成的匹配对数总和。

::::info[汉明距离为 $0$]{open}
$P_0$ 显然等于 $C_0$，因为此时两个串要求必须相同。
::::

::::info[汉明距离为 $1$]{open}
汉明距离为 $1$ 的两个串，只有把唯一不同的那个字符变成通配符才能匹配，贡献了 $1 \times C_1$。

但如果两个串本来就相同，那他随便挑一个位置变成通配符都能匹配，贡献了 $M \times C_0$。

即 $P_1=M \cdot C_0+C_1$。
::::

::::info[汉明距离为 $2$]{open}
类似的，如果两个串本来就相同，那么他会贡献 $\binom{M}{2} \times C_0$。

如果这两个串的汉明距离为 $1$，假设他们在第 $p$ 位不同，那么必须在第 $p$ 位用一个通配符，另一个通配符就可以在剩下的 $M-1$ 个位置里随便挑了，贡献了 $(M-1) \times C_1$。

如果这两个串的汉明距离为 $2$，显然这 $2$ 个通配符都要放在不同的字符位置上，所以贡献了 $1 \times C_2$。

即 $P_2=\binom{M}{2} C_0+(M-1)C_1+C_2$。
::::

整理一下，得到：

$$
\begin{cases}
C_0=P_0 \\
C_1=P_1-M \cdot C_0 \\
C_2=P_2-\binom{M}{2} C_0-(M-1)C_1
\end{cases}
$$

那么答案就是 $C_0+C_1+C_2$。

计算 $P_0, P_1, P_2$ 的时候就可以直接暴力枚举通配符的位置，然后统计一下出现次数即可。

时间复杂度为 $O(M^2N)$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=2e5+5;
int n,m,f[10];
string a[maxn],b[maxn];
unordered_map<string,int> cnt;
signed main() {
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    for (int i=1;i<=n;i++)
        cin>>a[i];
    f[0]=1;
    for (int i=1;i<=m;i++)
        f[i]=f[i-1]*i;
    
    for (int i=1;i<=n;i++)
        cnt[a[i]]++;
    int p0=0;
    for (auto [x,y]:cnt)
        p0+=y*(y-1)/2;

    int p1=0;
    for (int i=0;i<m;i++) {
        cnt.clear();
        for (int j=1;j<=n;j++) {
            string cur=a[j];
            cur[i]='*';
            cnt[cur]++;
        }
        for (auto [x,y]:cnt)
            p1+=y*(y-1)/2;
    }

    int p2=0;
    for (int i=0;i<m;i++)
        for (int j=i+1;j<m;j++) {
            cnt.clear();
            for (int k=1;k<=n;k++) {
                string cur=a[k];
                cur[i]=cur[j]='*';
                cnt[cur]++;
            }
            for (auto [x,y]:cnt)
                p2+=y*(y-1)/2;
        }
    
    int c0=p0;
    int c1=p1-m*c0;
    int c2=p2-m*(m-1)/2*c0-(m-1)*c1;
    cout<<c0+c1+c2;
    return 0;
}
```

---

### 题解 9：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-11-10 13:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i9qwxfx2

[题目传送门](https://www.luogu.com.cn/problem/AT_abc483_e)

## 题目思路

首先，很容易想到，如果两个字符串的汉明距离为 $k$，那么将所有不相同的一对位置全部赋值为一个通配符后，这两个新字符串一定是相等的，下文将这种新字符串称为两个原字符串的模板串。

首先有一个比较暴力的思路，对于每一个字符串，我们可以先生成与这个字符串汉明距离为 $0$、$1$、$2$ 的模板串，统计每一个模板串的出现次数，最后遍历所有出现过的模板串，计算出匹配的总次数即可。由于字符串长度非常小，这样做也不会超时。

但是，同一对字符串可能会被多次匹配。举个例子，如果两个字符串完全相同，那么这两个字符串的所有模板串都会匹配。所以，我们需要对匹配对数去重。

首先，我们设 $x_0$ 表示实际上汉明距离为 $0$ 的字符串对数，$x_1$ 表示实际上汉明距离为 $1$ 的字符串对数，$x_2$ 表示实际上汉明距离为 $2$ 的字符串对数。再设 $f_0$ 表示计算出的汉明距离为 $0$ 的字符串对数，$f_1$ 表示计算出的汉明距离为 $1$ 的字符串对数，$f_2$ 表示计算出的汉明距离为 $2$ 的字符串对数。

接下来，分别对三种情况分类讨论。

若汉明距离为 $0$，则计算出距离为 $0$ 的个数就等于实际个数，其他距离不会被匹配，一定都为 $0$。

若汉明距离为 $1$，那么计算出的距离为 $1$ 的个数等于总位数乘以实际上距离为 $0$ 的个数再加上实际上距离为 $1$ 的个数。

同理，若汉明距离为 $2$，那么计算出的距离为 $2$ 的个数等于在串中选择两个位置的方案数乘以实际上距离为 $0$ 的个数，再加上去除这一位后的总位数乘以实际上距离为 $1$ 的个数再加上实际上距离为 $2$ 的个数。

设字符串的长度为 $m$，那么有以下三条公式：

$$
\begin{cases}
f_0=x_0 \\
f_1=m \times x_0 + x_1 \\
f_2=\dfrac{m \times (m-1) \times x_0}{2}+(m-1) \times x_1 + x_2
\end{cases}
$$

然后将这三个等式分别解出来即可，只需要简单的运算，此处省略。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m;
unordered_map<string,int>cnt0,cnt1,cnt2;
string s;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0); 
	cin>>n>>m;
	int f0=0,f1=0,f2=0;
	for(int i=1;i<=n;i++){
		cin>>s;
		for(int mask=0;mask<(1<<m);mask++){
			int b=__builtin_popcount(mask);
			if(b>2)continue;
			string t=s;
			for(int p=0;p<m;p++)
				if(mask>>p&1)t[p]='*';
			if(b==0)f0+=cnt0[t],cnt0[t]++;
			if(b==1)f1+=cnt1[t],cnt1[t]++;
			if(b==2)f2+=cnt2[t],cnt2[t]++;
		}
	}
	int c1=m*(m-1)/2;
	int ans0=f0;
	int ans1=f1-m*ans0;
	int ans2=f2-c1*ans0-(m-1)*ans1;
	cout<<ans0+ans1+ans2;
	return 0;
}
```

---

### 题解 10：题解：笔误串子对

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2026-11-07 22:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7asqemxz

> 有 $n$ 个长度为 $m$ 的字符串，由小写英文字母组成。第 $i$ 个字符串为 $s_i$。求满足 $s_i$ 与 $s_j$ 的距离 $\le 2$ 的整数对 $(i,j)(1\le i < j\le n)$ 的数量。
> 
> 长度为 $k$ 的字符串 $A$ 和 $B$ 之间的距离，是指满足 $1 \le i \le k$ 且 $A$ 的第 $i$ 个字符与 $B$ 的第 $i$ 个字符不同的整数 $i$ 的数量。
>
> $2\le n\le 2\times 10^5$，$2\le m \le 6$。

注意到虽然 $n$ 很大，但是 $m$ 非常的小。比较显然的做法是，对于每个字符串，我们直接生成出和他的距离不超过 $2$ 的字符串，然后在这 $n$ 个字符串里用 `std::unordered_map` 找，或者在 Trie 树上跑 dfs，一边跑一边记录一下同一位置不同字符的数量，然后你发现会直接 TLE。

那么我们逆向思考一下，既然改不同不行，那我们就找相同。注意到，如果两个串的距离 $\le 2$，那么它们必然至少有 $m-2$ 个位置上的字符是完全相同的。由于我们不知道具体是哪几位相同，且 $m$ 非常小，我们干脆直接枚举被删除的位置，将剩下的字符拼接成新串用 `std::unordered_map` 进行匹配统计。具体来说：

- 一个位置都不删：此时能匹配上的字符串必然完全相同。如果某个原串出现了 $c_i$ 次，根据组合数，它能内部配对的对数为 $\frac{c_i(c_i-1)}{2}$。统计所有原串，即可得到距离为 $0$ 的字符串对数，记为 $d_0$。

- 恰好删掉一个位置：考虑枚举删掉 $1$ 个位置，这样就有 $m$ 种删法，将剩下长度为 $m-1$ 的字符串进行匹配，将产生的总匹配对数记为 $D_1$。但我们发现，原本距离为 $0$ 的字符串对在这里又被统计了，因为对于完全相同的串，无论删掉哪一位，剩下的依然相同，$m$ 种删法会使得它们又被统计 $m$ 次。因此，我们需要把多算的减掉，这样就可以得出距离恰好为 $1$ 的对数为 $d_1 = D_1 - m \cdot d_0$。

- 恰好删掉两个位置：同样的，我们枚举删掉 $2$ 个位置，也就有 $\frac{m(m-1)}{2}$ 种删法，将剩下长度为 $m-2$ 的字符串进行匹配，可以记产生的总匹配对数记为 $D_2$。同理，这里距离为 $0,1$ 的又会被重复统计一次，对于原本距离为 $0$ 的串对，任意删掉 $2$ 个位置都能匹配上，被重复统计了$\frac{m(m-1)}{2}$ 次；而原本距离恰好为 $1$ 的串对，只要删除的 $2$ 个位置中包含了它们唯一不同的那个位置（有 $m-1$ 种删法），也能匹配上，被重复统计了 $m-1$ 次。因此，距离恰好为 $2$ 的对数即为：$d_2 = D_2 - \frac{m(m-1)}{2} \cdot d_0 - (m-1) \cdot d_1$



最后，将三种情况相加，$ans = d_0 + d_1 + d_2$ 即为最终答案。

::::warning[注意事项]
- 如果你担心 `std::unordered_map` 被卡，可以参考 [link](https://codeforces.com/blog/entry/62393)。
- 注意使用 `long long`。
::::

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(a, b, c) for (auto a = b; a <= c; ++a)
#define per(a, b, c) for (auto a = b; a >= c; --a)

#define int long long

const int N = 2e5 + 10;
int n, m;

string del1(string s, int idx) { 
  string res;
  rep (i, 0, m - 1) if (i != idx) res += s[i];
  return res;
}

string del2(string s, int idx, int idx2) { 
  string res;
  rep (i, 0, m - 1) if (i != idx && i != idx2) res += s[i];
  return res;
}

signed main() {
  cin >> n >> m;
  vector<string> s(n + 1);
  unordered_map<string, int> mp;
  rep (i, 1, n) {
    cin >> s[i];
    ++mp[s[i]];
  }
  int d0 = 0;
  for (auto &it : mp) {
    int y = it.second;
    d0 += y * (y - 1) / 2;
  }
  int d01 = 0;
  rep (i, 0, m - 1) {
    unordered_map<string, int> mp;
    rep (j, 1, n) mp[del1(s[j], i)]++;
    for (auto &it : mp) {
      int y = it.second;
      d01 += y * (y - 1) / 2;
    }
  }
  int d1 = d01 - m * d0;
  int d012 = 0;
  rep (i, 0, m - 1) {
    rep (j, 0, i - 1) {
      unordered_map<string, int> mp;
      rep (k, 1, n) mp[del2(s[k], i, j)]++;
      for (auto &it : mp) {
        int y = it.second;
        d012 += y * (y - 1) / 2;
      }
    }
  }
  int d2 = d012 - m * (m - 1) / 2 * d0 - (m - 1) * d1;
  cout << d0 + d1 + d2 ;
}
```

---

### 题解 11：题解AT_abc483_e【[ABC483E] Typo Pairs】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-11-15 09:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/14l0fi7s

一道字符串与容斥思维题。

观察到 $M$ 极小，这提示我们可以利用状态压缩来避开复杂的枚举。

定义以下统计量：
- $c_0$：汉明距离恰好为 $0$（即完全相同）的字符串对数。
- $c_1$：汉明距离不超过 $1$ 的字符串对数。
- $c_2$：汉明距离不超过 $2$ 的字符串对数。

由于汉明距离为 $0$ 的字符串对，在统计不超过 $1$ 时会被计入，在统计不超过 $2$ 时更会被多次计入。我们需要通过容斥剔除重复计算的部分：

1. 计算恰好为 $1$ 的对数：
   在 $c_1$ 中，每对相同字符串被计算了 $1$ 次，因此恰好为 $1$ 的对数为 $c_1 - c_0$。

2. 计算恰好为 $2$ 的对数：
   在 $c_2$ 中，相同字符串对被计算了 $\binom{M}{2}$ 次，恰好为 $1$ 的字符串对被计算了 $M-1$ 次。因此恰好为 $2$ 的对数为 $c_2 - c_0\binom{M}{2} - (c_1-c_0)(M-1)$。

最终答案为三类对数之和：
$$ans = c_2 - c_0\left(\binom{M}{2} - 1\right) - (c_1-c_0)(M-2)$$
具体实现：将每个字符串压缩为一个整数，用哈希表统计每种压缩状态的出现次数。
- $c_0$：直接统计每种状态内部选 $2$ 个的组合数。
- $c_1$：枚举每个状态，再枚举修改 $1$ 个字符（共 $|\Sigma|M$ 种），将对应状态的频数累加。
- $c_2$：枚举每个状态，再枚举修改 $2$ 个字符（共 $|\Sigma|^2\binom{M}{2}$ 种），将对应状态的频数累加。
  
时间复杂度 $O(N + |\Sigma|^2 M^2)$。

---

### 题解 12：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：csxx601cjy（UID 1283951）
- 发布时间：2026-11-12 21:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i84rti5q

我们可以记录一个字符串汉明距离 $\le 2$，$\le 1$ 和 $\le 0$ 的字符串数量，然后利用容斥原理，去除重复计数的，就可以求出答案。

首先对于所有长度 $<6$ 的字符串，在后面补上 `a`，使其长度达到 $6$，不会影响答案正确性。

对于汉明距离 $\le 2$ 的，可以挑两个位置打上遮蔽符号 `#`，只比较余下的 $4$ 个位置。如果这 $4$ 个位置相同，就说明汉明距离 $\le 2$。

对于汉明距离 $\le 1$ 的，可以挑一个位置打上遮蔽符号 `#`，只比较余下的 $5$ 个位置。如果这 $5$ 个位置相同，就说明汉明距离 $\le 1$。

重点来了，如何用容斥原理统计个数，才能做到不重不漏。代码中 $x,y,z$ 分别代表在遮蔽 $0,1,2$ 位的情况下，有多少个相同的字符串。则汉明距离为 $1$ 的字符串个数为 $y-6x$（因为汉明距离为 $0$ 的字符串被重复统计了 $6$ 次）。再通过计算得到，汉明距离为 $1$ 的字符串再 $z$ 里面重复统计了 $5$ 次，所以要减去 $4$ 倍。汉明距离为 $0$ 的在 $z$ 里被重复统计了 $15$ 次，所以减去 $14$ 倍。最终减去字符串本身。得到计算公式：$z-4(y-6x)-14x-1$。

以下是我的代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n,m,cnt1[6][15000000],cnt2[6][6][600000];
long long ans;
unordered_map<int,int>cnt0;
string s[N];
int calc(string &s){//把一个字符串转成数字方便统计，事实上直接umap也可以
	int res=0;
	for(char i:s)if(isalpha(i))res=res*26+i-'a';
	return res;
}
int main(){
	cin>>n>>m;
	for(int k=1;k<=n;k++){
		cin>>s[k];
		for(int i=0;i<6-m;i++)s[k]+="a";
		cnt0[calc(s[k])]++;
		for(int i=0;i<6;i++){
			string tmp=s[k];
			tmp[i]='#';
			cnt1[i][calc(tmp)]++;
		}
		for(int i=0;i<6;i++){
			for(int j=i+1;j<6;j++){
				string tmp=s[k];
				tmp[i]=tmp[j]='#';
				cnt2[i][j][calc(tmp)]++;
			}
		}
	}
	for(int k=1;k<=n;k++){
		long long x=cnt0[calc(s[k])],y=0,z=0;
		for(int i=0;i<6;i++){
			string tmp=s[k];
			tmp[i]='#';
			y+=cnt1[i][calc(tmp)];
		}
		for(int i=0;i<6;i++){
			for(int j=i+1;j<6;j++){
				string tmp=s[k];
				tmp[i]=tmp[j]='#';
				z+=cnt2[i][j][calc(tmp)];
			}
		}
		ans+=z-(y-x*6)*4-x*14-1;
	}
	cout<<ans/2;
	return 0;
}
```

我感觉这题是有其他做法的，问了一下 gpt，还确实给我找出来一个，不需要用到容斥原理，想看的可以研究一下。

:::info[其他做法]
```cpp
#include <bits/stdc++.h>
using namespace std;

using u32 = uint32_t;
using u64 = uint64_t;
using i64 = long long;

// 记录的二进制布局（从低位到高位）：
// [权重 18 位][是否改小 1 位][修改位置 3 位][字符串 30 位]
constexpr int WEIGHT_BITS = 18;
constexpr int DOWN_SHIFT = 18;
constexpr int POS_SHIFT = 19;
constexpr int KEY_SHIFT = 22;
constexpr u64 WEIGHT_MASK = (1ULL << WEIGHT_BITS) - 1;

u64 make_record(u32 key, int pos, bool down, int weight) {
    return (u64(key) << KEY_SHIFT)
         | (u64(pos) << POS_SHIFT)
         | (u64(down) << DOWN_SHIFT)
         | u64(weight);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M;
    cin >> N >> M;

    unordered_map<u32, int> freq;
    freq.max_load_factor(0.7f);
    freq.reserve(N);

    for (int i = 0; i < N; ++i) {
        string s;
        cin >> s;

        u32 code = 0;
        for (int p = 0; p < M; ++p) {
            code |= u32(s[p] - 'a') << (5 * p);
        }
        ++freq[code];
    }

    i64 answer = 0;

    // 距离为 0。
    for (const auto &[code, weight] : freq) {
        answer += 1LL * weight * (weight - 1) / 2;
    }

    vector<u64> records;
    records.reserve(size_t(freq.size()) * M * 25);

    for (const auto &[code, weight] : freq) {
        for (int p = 0; p < M; ++p) {
            int shift = 5 * p;
            int old_char = (code >> shift) & 31U;

            u32 base = code & ~(31U << shift);

            for (int new_char = 0; new_char < 26; ++new_char) {
                if (new_char == old_char) continue;

                u32 changed = base | (u32(new_char) << shift);

                // 距离为 1：只枚举字符改大的方向，避免重复。
                if (new_char > old_char) {
                    auto it = freq.find(changed);
                    if (it != freq.end()) {
                        answer += 1LL * weight * it->second;
                    }
                }

                // 用于统计距离为 2 的字符串对。
                records.push_back(
                    make_record(changed, p, new_char < old_char, weight)
                );
            }
        }
    }

    // 后面只需要 records，释放哈希表。
    unordered_map<u32, int>().swap(freq);

    // 排序后，修改结果相同的记录连续；
    // 同一修改结果内，修改位置也按升序排列。
    sort(records.begin(), records.end());

    size_t i = 0;

    while (i < records.size()) {
        u32 key = u32(records[i] >> KEY_SHIFT);

        // 已处理的、更早位置上的“改小”记录的总权重。
        i64 earlier_down = 0;

        while (i < records.size()
               && u32(records[i] >> KEY_SHIFT) == key) {
            int pos = int((records[i] >> POS_SHIFT) & 7ULL);

            i64 all_weight = 0;
            i64 down_weight = 0;

            // 收集当前修改位置的全部记录。
            while (i < records.size()
                   && u32(records[i] >> KEY_SHIFT) == key
                   && int((records[i] >> POS_SHIFT) & 7ULL) == pos) {
                u64 record = records[i];

                i64 weight = i64(record & WEIGHT_MASK);
                bool down = ((record >> DOWN_SHIFT) & 1ULL) != 0;

                all_weight += weight;
                if (down) down_weight += weight;

                ++i;
            }

            // 较早位置改小，当前较晚位置任意修改。
            answer += earlier_down * all_weight;

            // 当前这一位置只能与后续位置匹配。
            earlier_down += down_weight;
        }
    }

    cout << answer << '\n';
    return 0;
}

```

:::

---

### 题解 13：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：Sjdjcook（UID 1082433）
- 发布时间：2026-11-11 14:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0hyjzt5r

# [AT\_abc483\_e](https://www.luogu.com.cn/problem/AT_abc483_e)

题目要求求出汉明顿距离不大于 2 的串对个数，发现字符串长度很小，考虑枚举是哪零/一/二位不同，字符串哈希之后用哈希表存储每个串出现的次数。\
枚举复杂度约为 $O({m \choose 2}\times m)$，可以近似认为 $O(m^3)$。

这样会算重，考虑容斥。\
距离为 1 的串会算重 $1-m$ 次，距离为 0 的串会算重 ${m-1 \choose 2}-1$ 次，距离为 2 的串不会算重。

总复杂度 $O(nm^3)$。

## Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
#define uint unsigned int
#define ll long long
#define N 200010
#define il inline
il int read(){
	int x=0;
	char c=getchar();
	while(!isdigit(c)) c=getchar();
	while(isdigit(c)) x=x*10+c-48,c=getchar();
	return x;
}
int n,m;
char c[6],tmp[6];
vector<int> pos;
unordered_map<int,int> mp;
ll ans;
int gethsh(char c[]){
	int hsh=0;
	for(int i=0;i<m;i++) hsh=hsh*27+c[i]-'a';
	return hsh;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=0;i<(1<<m);i++){
		if(__builtin_popcount(i)<=2) pos.emplace_back(i);
	}
	for(int i=1;i<=n;i++) {
		for(int j=0;j<m;j++) cin>>c[j];
		for(int mask:pos){
			for(int j=0;j<m;j++){
				if(mask>>j&1) tmp[j]=(char)('z'+1);
				else tmp[j]=c[j];	
			}
			int hsh=gethsh(tmp);
			if(__builtin_popcount(mask)==0){
				ans+=1ll*(m-2)*(m-1)/2*mp[hsh];
			}else if(__builtin_popcount(mask)==1){
				ans+=1ll*(2-m)*mp[hsh];
			}else ans+=mp[hsh];
			++mp[hsh];
		}	
	}
	cout<<ans;
}

```

---

### 题解 14：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：David_H_（UID 238981）
- 发布时间：2026-11-10 21:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ezoba5eh

咋没人写 Trie 啊。

## 题意

求 Hamming 距离为 2 的所有字符串对。

## 思路

很显然我们可以直接搬到 Trie 上进行 dfs 解决，这等价于我们有两次任意走动的机会，然后求最后的总匹配数。

这样的朴素实现时间复杂度是 $O(n|\Sigma|^2m^2)\simeq O(nm^2)$ 的，理论上可以跑过，可是实际上跑不过去。

所以进行一点剪枝，我们注意到如果剩下的位数等于我们当前的修改次数那子树都可以了。并且我们枚举的时候只枚举那些真的有子树的节点（通过维护 `mask`）。

进行了这样的优化之后可以跑过这道题。

## Code

```cpp
#include <bits/stdc++.h>

using std::begin, std::end;
using std::cin, std::cout;
using std::min, std::max;
using std::pair, std::vector;
using std::string;

#define all(x) std::begin(x), std::end(x)
#define sz(x) (int) (x).size()

using i64 = long long;
using u64 = unsigned long long;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = pair<int, int>;
using vi = vector<int>;

const int MAXN = 2e5 * 6 + 5;

int n, m;

struct Trie {
    struct Node {
        int cnt = 0;
        int son[26] = {};
        int mask = 0;
    } trie[MAXN];

    int tot = 1;

    void insert(const string &s, int cnt) {
        int cur = 1;
        trie[cur].cnt += cnt;
        for (char ch : s) {
            int c = ch - 'a';
            if (!trie[cur].son[c]) {
                trie[cur].son[c] = ++tot;
                trie[cur].mask |= 1 << c;
            }
            cur = trie[cur].son[c];
            trie[cur].cnt += cnt;
        }
    }

    int count(const string &s, int cur, int dep, int diff) {
        if (!cur)
            return 0;
        if (m - dep <= diff)
            return trie[cur].cnt;
        if (diff == 0) {
            while (dep < m) {
                cur = trie[cur].son[s[dep] - 'a'];
                if (!cur)
                    return 0;
                dep++;
            }
            return trie[cur].cnt;
        }
        int c = s[dep] - 'a';
        int ret = count(s, trie[cur].son[c], dep + 1, diff);
        int mask = trie[cur].mask & ~(1 << c);
        while (mask) {
            int i = __builtin_ctz(mask);
            mask &= mask - 1;
            ret += count(s, trie[cur].son[i], dep + 1, diff - 1);
        }
        return ret;
    }
    int count(const string &s) { return count(s, 1, 0, 2); }
} t;

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    cin >> n >> m;
    vector<string> a(n);
    for (auto &s : a)
        cin >> s;
    std::sort(all(a));
    i64 ans = 0;
    for (int i = 0; i < n;) {
        int j = i + 1;
        while (j < n && a[j] == a[i])
            j++;
        int cnt = j - i;
        ans += 1ll * t.count(a[i]) * cnt;
        ans += 1ll * cnt * (cnt - 1) / 2;
        t.insert(a[i], cnt);
        i = j;
    }
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 15：题解：AT_abc483_e [ABC483E] Typo Pairs

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-11-10 14:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9oujyws7

**对于每一个串 $s$：**

首先有一个显然的想法：

> 对于汉明距离为 $2$，我们就枚举位置 $1\le i<j\le m$，将 $s_i,s_j$ 变成 $\texttt\#$，然后插入桶；查询也是如此。数量记为 $X$。
> 
> 为 $1$ 就只枚举 $i$。数量记为 $Y$。
>
> 以及为 $0$：这个桶的数量为 $Z$。


但是这样会重复计算。

设 $dis_x$ 表示与 $s$ 汉明距离为 $x$ 的个数。

- $dis_0=Z-1$，因为要排除自己。
- $dis_1=Y-mZ$，因为每一个完全相同的，都会被匹配 $m$ 次。
- $dis_2=X-\dfrac{m(m-1)}{2}Z-(m-1)dis_1$。因为每一个完全相同的会被计算 $\dfrac{m(m-1)}{2}$ 次。然后每个距离为 $1$ 的会被在 $j\neq i$ 共 $m-1$ 个 $j$ 多计算。



```cpp
#include<bits/stdc++.h>
#define endl '\n'
using namespace std;
#define fir(i, l, r) for(int i = l; i <= r; i++)
#define fpr(i, r, l) for(int i = r; i >= l; i--)
const int maxn = 2e5 + 10;
string s[maxn];
unordered_map <string, int> t, t2, t3;
#define int long long
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    int n, m, X, Y, Z;
    cin >> n >> m;
    fir(i, 1, n){
        cin >> s[i];
        fir(j, 0, m - 1){
            fir(k, j + 1, m - 1){
                char o1 = s[i][j], o2 = s[i][k];
                s[i][j] = '#', s[i][k] = '#';
                t[s[i]]++, s[i][j] = o1, s[i][k] = o2;
            }
        }
        fir(j, 0, m - 1){
            char o = s[i][j];
            s[i][j] = '#';
            t2[s[i]]++, s[i][j] = o;
        }
        t3[s[i]]++;
    }
    int ans = 0;
    fir(i, 1, n){
        int X = 0, Y = 0, Z = t3[s[i]];
        fir(j, 0, m - 1){
            fir(k, j + 1, m - 1){
                char o1 = s[i][j], o2 = s[i][k];
                s[i][j] = '#', s[i][k] = '#';
                X += t[s[i]], s[i][j] = o1, s[i][k] = o2;
            }
        }
        fir(j, 0, m - 1){
            char o = s[i][j];
            s[i][j] = '#';
            Y += t2[s[i]], s[i][j] = o;
        }
        int dis1 = Y - m * Z, dis2 = X - m * (m - 1) / 2 * Z - (m - 1) * dis1;
        ans += Z - 1 + dis1 + dis2;
    }
    cout << ans / 2 << endl;
    return 0;
}

```

---

